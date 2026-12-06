"""
TrueColorTools-specific data layer on top of AstroColor.

AstroColor owns spectra, filter profiles, photometric models, database
parsing and color processing. This module keeps only the glue that is
specific to TCT:

- automatic configuration of AstroColor's filter search folders on import;
- reading TCT spectrum files with TCT extension conventions;
- the `DatabaseEntry` wrapper that adds database metadata (`tags`) and
  file-based albedo spectra to `astrocolor.CelestialObject`;
- small adapters for inputs that AstroColor intentionally does not accept
  (numeric filter identifiers and TCT `ObjectName`).

Everything else should be imported from `astrocolor` directly.
"""

from collections.abc import Mapping
from pathlib import Path
from typing import Any
from warnings import filterwarnings

import astrocolor as ac
import numpy as np
import numpy.typing as npt
from astrocolor.errors import FilterNotFoundError, LowOverlapWarning

import truecolortools.data_import as di
from truecolortools.database import ObjectName

# TCT renders every database object over the full visible range, while many
# spectra cover only part of it, so AstroColor extrapolates the edges and emits
# `LowOverlapWarning` for nearly every object. The extrapolation is intended
# here, so the warning is muted for TCT's own call sites only: other AstroColor
# users in the same process (and our tests' direct calls) still see it.
filterwarnings(
    action='ignore',
    category=LowOverlapWarning,
    module=r'truecolortools(\.|$)',
    append=True,
)

# TCT was designed for the optical-to-mid-infrared range. AstroColor's own
# grid limit is much wider (meters); keeping TCT's 3 μm cap avoids allocating
# tens of thousands of points for far-infrared tails in FITS files.
TCT_MAX_WAVELENGTH_NM = 3000


# AstroColor is the source of truth for filter lookup. TCT keeps downloaded
# profiles and hand-maintained profiles in its working directory.
def configure_filter_paths(base_dir: str | Path | None = None) -> None:
    """
    Points AstroColor at TCT's local filter folders.

    This runs automatically when this module is imported. Do not call it from
    entry points or tests; the only intended caller is the module-level hook at
    the bottom of this file.

    Args:
    - base_dir: project working directory; the current directory by default.
    """
    root = Path.cwd() if base_dir is None else Path(base_dir)
    cached = root / 'cached_filters'
    cached.mkdir(parents=True, exist_ok=True)
    ac.Config.set_cached_filters_folder(cached)
    custom = root / 'custom_filters'
    if custom.is_dir():
        ac.Config.set_custom_filters_folder(custom)


def _clip_arrays_to_tct_range(
    wavelength_nm: npt.ArrayLike,
    spectral_dist: npt.ArrayLike,
    standard_deviation: npt.ArrayLike | None = None,
) -> tuple[npt.NDArray[np.floating], npt.NDArray[np.floating], npt.NDArray[np.floating] | None]:
    """ Trims parallel wavelength/brightness arrays above TCT's 3 μm limit. """
    nm = np.asarray(wavelength_nm)
    sd = np.asarray(spectral_dist)
    std = None if standard_deviation is None else np.asarray(standard_deviation)
    if nm.size == 0 or float(np.nanmax(nm)) <= TCT_MAX_WAVELENGTH_NM:
        return nm, sd, std
    mask = nm <= TCT_MAX_WAVELENGTH_NM
    nm = nm[mask]
    sd = sd[mask]
    if std is not None:
        std = std[mask]
    return nm, sd, std


def _limit_content_wavelengths(data: dict[str, Any]) -> None:
    """ Applies TCT's wavelength cap to arrays and generated database grids. """
    nm = data.get('wavelength_nm')
    if nm is not None:
        nm_array = np.asarray(nm)
        mask = nm_array <= TCT_MAX_WAVELENGTH_NM
        if not np.all(mask):
            data['wavelength_nm'] = nm_array[mask]
            for key in (
                'spectral_dist', 'uncertainty',
                'sd_geometric', 'std_geometric',
                'sd_spherical', 'std_spherical',
            ):
                values = data.get(key)
                if values is not None and np.shape(values)[:1] == (nm_array.size,):
                    data[key] = np.asarray(values)[mask]
    for key in ('nm_range', 'spectral_slope'):
        grid = data.get(key)
        if isinstance(grid, dict) and float(grid.get('stop', 0)) > TCT_MAX_WAVELENGTH_NM:
            data[key] = {**grid, 'stop': TCT_MAX_WAVELENGTH_NM}


def _common_wavelength_grid(spectra: list[ac.Spectrum]) -> npt.NDArray[np.integer]:
    """
    Returns the common part of the 5-nm grids of several spectra.

    Separate albedo files may cover slightly different ranges (for example,
    one ends at 2985 nm and the other at 3000 nm after TCT's wavelength cap).
    AstroColor accepts one wavelength axis for both albedo arrays, so the
    files must be truncated to their overlap before being passed to it.
    """
    start = max(float(spectrum.wavelength_nm[0]) for spectrum in spectra)
    stop = min(float(spectrum.wavelength_nm[-1]) for spectrum in spectra)
    if start > stop:
        raise ValueError('Albedo spectra do not overlap in wavelength.')
    grid = spectra[0].wavelength_nm
    return grid[(grid >= start) & (grid <= stop)]


def _resample_spectrum_values(
    spectrum: ac.Spectrum,
    wavelength_nm: npt.ArrayLike,
) -> tuple[npt.NDArray[np.floating], npt.NDArray[np.floating] | None]:
    """
    Returns spectral values and standard deviations sampled at `wavelength_nm`.

    `read_spectrum_file` always returns a uniform 5-nm AstroColor grid, so
    only an explicit database grid can request off-grid points. Points beyond
    the file range are filled with its edge values.
    """
    target = np.asarray(wavelength_nm, dtype=float)
    standard_deviation = None if spectrum.standard_deviation is None else np.interp(
        target,
        spectrum.wavelength_nm,
        spectrum.standard_deviation,
    )
    return np.interp(
        target,
        spectrum.wavelength_nm,
        spectrum.spectral_dist,
    ), standard_deviation


def get_filter(name: str | float) -> ac.Filter:
    """
    Returns a filter profile by SVO FPS identifier or by wavelength in nm.

    AstroColor's `Filter.get()` accepts only SVO identifiers. TCT also allows
    numeric values as monochromatic filters, so that compatibility lives here.
    """
    if isinstance(name, str):
        try:
            wavelength = float(name)
        except ValueError:
            return ac.Filter.get(name)
        return ac.Filter.monochromatic(wavelength)
    return ac.Filter.monochromatic(float(name))


def read_spectrum_file(
    file: str | Path,
    name: object = None,
    is_emission_spectrum: bool = False,
) -> ac.Spectrum:
    """
    Reads a TCT spectrum file into an AstroColor `Spectrum`.

    TCT encodes wavelength and detector conventions in the file extension:
    `A` for angstroms, `U` for micrometers, `J` for energy density per
    frequency and `P` for photon counting. AstroColor has no file IO, so this
    adapter applies those conventions before constructing the object.

    Args:
    - file: path to a text or FITS file.
    - name: object name to attach to the spectrum.
    - is_emission_spectrum: interpret the input rows as spectral lines.
    """
    file = str(file)
    wavelength_nm, spectral_dist, standard_deviation = di.file_reader(file)
    wavelength_nm, spectral_dist, standard_deviation = _clip_arrays_to_tct_range(
        wavelength_nm, spectral_dist, standard_deviation
    )
    if wavelength_nm.size == 0:
        return ac.Spectrum.stub(name=name if name is not None else file)
    spectrum = ac.Spectrum(
        wavelength_nm,
        spectral_dist,
        standard_deviation,
        name=name if name is not None else file,
        is_emission_spectrum=is_emission_spectrum,
    )
    extension = file.split('.')[-1].upper()
    if 'J' in extension:
        spectrum = spectrum.convert_from_energy_spectral_density_per_frequency()
    elif 'P' in extension:
        spectrum = spectrum.convert_from_photon_spectral_density()
    return spectrum


def blackbody_spectrum(
    wavelength_nm: npt.ArrayLike,
    temperature: float,
    velocity: float = 0.0,
    vII: float = 0.0,
) -> ac.Spectrum:
    """
    Returns a Planck spectrum with optional Doppler and gravitational redshift.

    This is a thin adapter over `astrocolor.BlackBodyModel`; the name is
    converted to `ObjectName` because TCT's GUI translates object names.
    """
    spectrum = ac.get_spectrometry(
        ac.physical_models.BlackBodyModel(temperature, velocity, vII),
        wavelength_nm,
        clip=True,
    )
    if isinstance(spectrum, ac.Spectrum):
        spectrum.name = ObjectName(str(spectrum.name))
    return spectrum


# Solar normalization used by the "multiply by the Sun" GUI mode.
sun_norm = ac.scale_to_match_value(
    ac.get_standard_spectrum('Sun'),
    ac.Filter.get('Generic/Bessell.V'),
)


class DatabaseEntry:
    """
    A single TCT database record, backed by `astrocolor.CelestialObject`.

    The wrapper adds the two pieces of metadata that AstroColor deliberately
    leaves to the database layer:

    - `tags`: the categorization strings used by the GUI and table generator;
    - `file`, `file_geometric`, `file_spherical`: paths to spectra stored
      outside JSON5. They are read into `spectral_dist`, `sd_geometric` and
      `sd_spherical` respectively before the AstroColor object is created.

    Attributes:
    - `name` (ObjectName): parsed object name.
    - `tags` (list[str]): database tags.
    - `celestial_object` (ac.CelestialObject): parsed physical object.
    - `error` (str | None): filter error that forced the black fallback.

    A database entry that references an unavailable filter is rendered black
    instead of aborting the whole table or GUI session. The problem is reported
    on the console so the database can be fixed.
    """

    def __init__(self, name: object, content: Mapping[str, Any]) -> None:
        """
        Args:
        - name: TCT object name, `ObjectName` or a raw string.
        - content: a value from the JSON5 spectra database.
        """
        self.name = ObjectName.as_ObjectName(name)
        self.tags: list[str] = list(content.get('tags', []))
        self.error: str | None = None
        try:
            self.celestial_object = ac.CelestialObject(
                name=self.name,
                **self._expand_content(content),
            )
        except FilterNotFoundError as error:
            self.error = str(error)
            print(f'# Note for the database object "{self.name}"')
            print(f'- {error}')
            print('- The filter profile is unavailable, so the object is rendered black.')
            self.celestial_object = ac.CelestialObject(
                name=name,
                wavelength_nm=ac.visible_range,
                spectral_dist=np.zeros(ac.visible_range.shape),
                is_emissive=True,
            )

    @staticmethod
    def _expand_content(content: Mapping[str, Any]) -> dict[str, Any]:
        """ Expands TCT-only metadata and file keys into AstroColor arguments. """
        data = dict(content)
        data.pop('tags', None)

        file = data.pop('file', None)
        if file:
            # `is_emission_spectrum` is applied while reading the file, so it
            # must not be applied a second time by CelestialObject.
            is_emission = bool(data.pop('is_emission_spectrum', False))
            if is_emission:
                # Emission-line files must still be rendered as emissive.
                data['is_emissive'] = True
            spectrum = read_spectrum_file(
                file,
                name=file,
                is_emission_spectrum=is_emission,
            )
            data['wavelength_nm'] = spectrum.wavelength_nm
            data['spectral_dist'] = spectrum.spectral_dist
            if spectrum.standard_deviation is not None:
                data['uncertainty'] = spectrum.standard_deviation

        albedo_spectra: dict[str, tuple[str, ac.Spectrum]] = {}
        for file_key, value_key, std_key in (
            ('file_geometric', 'sd_geometric', 'std_geometric'),
            ('file_spherical', 'sd_spherical', 'std_spherical'),
        ):
            if file := data.pop(file_key, None):
                albedo_spectra[value_key] = (std_key, read_spectrum_file(file, name=file))

        if albedo_spectra:
            if 'wavelength_nm' in data:
                target_nm = np.asarray(data['wavelength_nm'])
            elif any(key in data for key in ('filters', 'color_indices', 'nm_range', 'spectral_slope')):
                # The primary data defines a photometric or generated grid;
                # keep the old behaviour and let AstroColor interpret the arrays.
                target_nm = None
            else:
                # A standalone albedo file also defines the spectral grid.
                target_nm = _common_wavelength_grid(
                    [spectrum for _, spectrum in albedo_spectra.values()]
                )
                data['wavelength_nm'] = target_nm

            for value_key, (std_key, spectrum) in albedo_spectra.items():
                values, standard_deviation = (
                    (spectrum.spectral_dist, spectrum.standard_deviation)
                    if target_nm is None
                    else _resample_spectrum_values(spectrum, target_nm)
                )
                data[value_key] = values
                if std_key not in data and standard_deviation is not None:
                    data[std_key] = standard_deviation

        _limit_content_wavelengths(data)
        return data

    @property
    def is_emissive(self) -> bool:
        """ Whether the object is rendered without albedo scaling. """
        return self.celestial_object.is_emissive

    def get_spectrum(
        self,
        albedo_type: str | None = None,
    ) -> tuple[ac.Spectrum | ac.Photospectrum, bool | None]:
        """
        Returns the requested albedo spectrum and its estimation status.

        This is a convenience alias for `CelestialObject.get_spectral_data()`.
        """
        return self.celestial_object.get_spectral_data(albedo_type)  # pyright: ignore[reportArgumentType]

    def __repr__(self) -> str:
        return f'DatabaseEntry(name={self.name!r}, tags={self.tags!r})'


# TCT is a working-directory application: set AstroColor's local filter folders
# as soon as the core is imported, so neither the GUI nor the tests can forget
# the setup. Entry points and tests must not call this separately.
configure_filter_paths()
