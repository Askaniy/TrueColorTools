""" Tests for the TCT database layer and DatabaseEntry. """

import astrocolor as ac
import json5
import numpy as np
import pytest

from truecolortools import core
from truecolortools.database import ObjectName


def test_object_name_parsing():
    obj_name = ObjectName('HZ43(8) (DA) | CALSPEC')
    assert obj_name.name() == 'HZ43(8)'
    assert obj_name.info() == 'DA'

    obj_name = ObjectName('HD 101452 (A2/3) | CALSPEC')
    assert obj_name.name() == 'HD 101452'
    assert obj_name.info() == 'A2/3'

    obj_name = ObjectName('(C/1900 AA1) 2099 AA9999')
    assert obj_name() == 'C/1900 AA₁ (2099 AA₉₉₉₉)'


def test_object_name_translation():
    assert ObjectName('Iocaste').name('ru') == 'Иокасте'
    assert ObjectName('PanSTARRS').name('ru') == 'PanSTARRS'


def test_database_entry_continuous_spectrum():
    content = {
        'tags': ['test', 'minor body'],
        'wavelength_nm': [500, 505, 510, 515],
        'spectral_dist': [1, 2, 3, 2],
        'geometric_albedo': ['Generic/Bessell.V', [0.5, 0.01]],
        'spherical_albedo': ['Generic/Bessell.V', 0.2],
    }
    entry = core.DatabaseEntry(ObjectName('Test object'), content)
    assert entry.name == ObjectName('Test object')
    assert entry.tags == ['test', 'minor body']
    assert not entry.is_emissive

    geometric = entry.celestial_object.spectral_data_geometric
    spherical = entry.celestial_object.spectral_data_spherical
    unscaled = entry.celestial_object.spectral_data_unscaled
    assert geometric is not None
    assert spherical is not None
    assert unscaled is not None
    spectrum, estimated = entry.get_spectrum('geometric')
    assert spectrum is geometric
    assert estimated is False
    assert entry.get_spectrum('spherical')[0] is spherical
    assert entry.get_spectrum(None)[0] is unscaled


def test_database_entry_unknown_filter_falls_back_to_black(capsys):
    content = {
        'tags': ['test'],
        'filters': ['Generic/Bessell.V', 'No/Such.Filter'],
        'spectral_dist': [1, 2],
    }
    entry = core.DatabaseEntry('Broken filter object', content)

    assert entry.error is not None
    assert 'No/Such.Filter' in entry.error
    assert entry.tags == ['test']
    assert entry.is_emissive
    spectrum, estimated = entry.get_spectrum('geometric')
    assert estimated is None
    assert spectrum.spectral_size > 0
    assert not np.any(spectrum.spectral_dist)

    color_system = ac.ColorSystem('sRGB', 'Illuminant E')
    color = ac.ColorPoint.from_spectral_data(spectrum).to_color_system(color_system)
    settings = ac.DisplaySettings(
        color_system=color_system,
        gamma_correction=True,
        maximize_brightness=True,
        scale_factor=1,
    )
    color_array, _ = color.render(settings)
    np.testing.assert_array_equal(color_array, [0., 0., 0.])

    output = capsys.readouterr().out
    assert 'Broken filter object' in output
    assert 'No/Such.Filter' in output
    assert 'rendered black' in output


def test_database_entry_file_expansion(tmp_path):
    file = tmp_path / 'spectrum.txt'
    file.write_text('500 1\n505 2\n510 3\n', encoding='UTF-8')
    entry = core.DatabaseEntry(
        'File object',
        {'tags': ['file'], 'file': str(file)},
    )
    assert entry.tags == ['file']
    assert entry.celestial_object.spectral_data_unscaled is not None
    np.testing.assert_allclose(
        entry.celestial_object.spectral_data_unscaled.spectral_dist,
        [1, 2, 3],
    )


def test_database_entry_geometric_and_spherical_files(tmp_path):
    geometric_file = tmp_path / 'geometric.txt'
    geometric_file.write_text('500 0.1\n505 0.2\n510 0.3\n', encoding='UTF-8')
    spherical_file = tmp_path / 'spherical.txt'
    spherical_file.write_text('500 0.05\n505 0.1\n510 0.15\n', encoding='UTF-8')
    entry = core.DatabaseEntry(
        'Two albedos',
        {
            'tags': ['file'],
            'wavelength_nm': [500, 505, 510],
            'file_geometric': str(geometric_file),
            'file_spherical': str(spherical_file),
        },
    )
    geometric = entry.celestial_object.spectral_data_geometric
    spherical = entry.celestial_object.spectral_data_spherical
    assert geometric is not None
    assert spherical is not None
    np.testing.assert_allclose(geometric.spectral_dist, [0.1, 0.2, 0.3])
    np.testing.assert_allclose(spherical.spectral_dist, [0.05, 0.1, 0.15])


def test_database_entry_geometric_and_spherical_files_different_grids(tmp_path):
    geometric_file = tmp_path / 'geometric.txt'
    geometric_file.write_text('500 0.1\n505 0.2\n510 0.3\n', encoding='UTF-8')
    spherical_file = tmp_path / 'spherical.txt'
    spherical_file.write_text('500 0.05\n505 0.1\n', encoding='UTF-8')
    entry = core.DatabaseEntry(
        'Two albedos with different grids',
        {
            'tags': ['file'],
            'file_geometric': str(geometric_file),
            'file_spherical': str(spherical_file),
        },
    )
    geometric = entry.celestial_object.spectral_data_geometric
    spherical = entry.celestial_object.spectral_data_spherical
    assert geometric is not None
    assert spherical is not None
    assert geometric.spectral_size == spherical.spectral_size == 2
    np.testing.assert_array_equal(geometric.wavelength_nm, [500, 505])
    np.testing.assert_array_equal(spherical.wavelength_nm, [500, 505])
    np.testing.assert_allclose(geometric.spectral_dist, [0.1, 0.2])
    np.testing.assert_allclose(spherical.spectral_dist, [0.05, 0.1])


def test_expand_content_maps_file_keys(tmp_path):
    primary = tmp_path / 'primary.txt'
    primary.write_text('500 1\n505 2\n510 3\n', encoding='UTF-8')
    geometric = tmp_path / 'geometric.txt'
    geometric.write_text('500 0.1\n505 0.2\n510 0.3\n', encoding='UTF-8')
    spherical = tmp_path / 'spherical.txt'
    spherical.write_text('500 0.05\n505 0.1\n510 0.15\n', encoding='UTF-8')

    expanded = core.DatabaseEntry._expand_content({  # pyright: ignore[reportPrivateUsage]
        'tags': ['discarded'],
        'file': str(primary),
        'file_geometric': str(geometric),
        'file_spherical': str(spherical),
    })

    assert 'tags' not in expanded
    assert 'file' not in expanded
    assert 'file_geometric' not in expanded
    assert 'file_spherical' not in expanded
    assert 'spectral_dist' in expanded
    assert 'sd_geometric' in expanded
    assert 'sd_spherical' in expanded
    np.testing.assert_allclose(expanded['spectral_dist'], [1, 2, 3])
    np.testing.assert_allclose(expanded['sd_geometric'], [0.1, 0.2, 0.3])
    np.testing.assert_allclose(expanded['sd_spherical'], [0.05, 0.1, 0.15])


def test_database_entry_emission_file_is_not_applied_twice(tmp_path):
    file = tmp_path / 'lines.txt'
    file.write_text('500 1\n600 2\n', encoding='UTF-8')
    entry = core.DatabaseEntry(
        'Emission lines',
        {
            'tags': ['emission'],
            'file': str(file),
            'is_emission_spectrum': True,
        },
    )
    assert entry.is_emissive
    spectrum = entry.get_spectrum(None)[0]
    assert spectrum.wavelength_nm[0] < 500
    assert spectrum.wavelength_nm[-1] > 600
    assert spectrum.spectral_dist.max() > 0


@pytest.mark.parametrize(
    ('database_file', 'object_name'),
    [
        ('spectra/01_stars.json5', 'Vega (A0 V) | CALSPEC'),
        ('spectra/02_solar_system.json5', 'Phoebe (S IX) | Grav2003, Miller2011'),
        pytest.param(
            'spectra/02_solar_system.json5',
            'Venus: Synthetic spectrum | VPL, Mallama2017a',
            marks=pytest.mark.filterwarnings('ignore::astrocolor.errors.SpectralAxisWarning'),
        ),
    ],
)
def test_real_database_entries(database_file: str, object_name: str):
    with open(database_file, encoding='UTF-8') as file:
        content = json5.load(file)[object_name]
    entry = core.DatabaseEntry(ObjectName(object_name), content)
    spectrum, _ = entry.get_spectrum('geometric')
    assert spectrum.spectral_size > 0
    assert np.all(np.isfinite(spectrum.spectral_dist))


@pytest.mark.filterwarnings('ignore::astrocolor.errors.NonFiniteValuesWarning')
@pytest.mark.parametrize(
    ('database_file', 'object_name', 'spherical_nm', 'spherical_value'),
    [
        ('spectra/02_solar_system.json5', 'Jupiter | Li2018', 678, 0.797),
        pytest.param(
            'spectra/04_minor_bodies.json5',
            '(101955) Bennu | Li2021',
            550,
            0.020,
            marks=pytest.mark.filterwarnings('ignore::astrocolor.errors.SpectralAxisWarning'),
        ),
    ],
)
def test_real_database_entries_with_two_albedos(
    database_file: str,
    object_name: str,
    spherical_nm: float,
    spherical_value: float,
):
    """ The two entries with separate geometric and spherical albedo files. """
    with open(database_file, encoding='UTF-8') as file:
        content = json5.load(file)[object_name]
    assert 'file_geometric' in content
    assert 'file_spherical' in content

    entry = core.DatabaseEntry(ObjectName(object_name), content)
    geometric, geometric_estimated = entry.get_spectrum('geometric')
    spherical, spherical_estimated = entry.get_spectrum('spherical')
    assert geometric_estimated is False
    assert spherical_estimated is False
    assert geometric.spectral_size == spherical.spectral_size
    assert np.all(np.isfinite(geometric.spectral_dist))
    assert np.all(np.isfinite(spherical.spectral_dist))

    # The files must keep the albedo values that were stored as a scalar before.
    spherical_at_nm, _ = ac.get_photometry(spherical, core.get_filter(spherical_nm))
    assert spherical_at_nm == pytest.approx(spherical_value, abs=0.02)
