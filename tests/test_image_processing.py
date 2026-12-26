"""Tests for spectral cube color rendering and its stabilization settings."""

from pathlib import Path

import astrocolor as ac
import numpy as np
from astropy.io import fits

import truecolortools.image_import as ii
import truecolortools.image_processing as ip


def _write_cube(path: Path, wavelength_nm: np.ndarray, data: np.ndarray) -> None:
    hdus = [
        fits.PrimaryHDU(),
        fits.ImageHDU(data=data, name='SCI'),
        fits.ImageHDU(data=wavelength_nm, name='WAVELENGTH'),
    ]
    fits.HDUList(hdus).writeto(path)


def test_parse_extrapolation_slope_bounds():
    assert ip.parse_extrapolation_slope_bounds('-5', '10') == (-5., 10.)
    assert ip.parse_extrapolation_slope_bounds(' -inf ', ' 10 ') == (-np.inf, 10.)
    assert ip.parse_extrapolation_slope_bounds('10', '-5') == (-5., 10.)

    # Missing, non-numeric and dash fields leave that side unbounded.
    for lower, upper in (
        ('', ''),
        (None, None),
        ('None', 'None'),
        ('—', '–'),
        ('-', 'text'),
        ('nan', 'nan'),
        ('', 'inf'),
        ('-inf', '-inf'),
    ):
        assert ip.parse_extrapolation_slope_bounds(lower, upper) is None
    assert ip.parse_extrapolation_slope_bounds('None', '10') == (-np.inf, 10.)
    assert ip.parse_extrapolation_slope_bounds('-5', '-') == (-5., np.inf)


def test_image_parser_clips_cube_edge_slope_by_default(tmp_path: Path):
    path = tmp_path / 'edge.fits'
    wavelength_nm = 475.0 + np.arange(86) * 5.0
    data = np.ones((wavelength_nm.size, 3, 3), dtype=np.float64)
    data[:, 2, 2] = 0.0
    # Positive bins at the blue edge followed by zeros produce an extreme
    # log-log extrapolation slope without the default physical prior.
    data[:, 1, 1] = 0.0
    data[:3, 1, 1] = [1.0, 0.1, 1e-20]
    _write_cube(path, wavelength_nm, data)

    images: list[ac.ColorImage] = []

    def log(_message: str, payload: object = None) -> None:
        if isinstance(payload, ac.ColorImage):
            images.append(payload)

    previous = ac.Config.extrapolation_slope_bounds
    ac.Config.extrapolation_slope_bounds = None
    try:
        ip.image_parser(
            image_mode=2,
            preview_flag=False,
            px_lower_limit=256 * 128,
            px_upper_limit=1_000_000,
            single_file=str(path),
            files=[],
            filters=[],
            formulas=[],
            sun_divide=False,
            sun_multiply=False,
            photons=False,
            upscale=False,
            log=log,
            extrapolation_slope_bounds=ip.DEFAULT_EXTRAPOLATION_SLOPE_BOUNDS,
        )
        assert ac.Config.extrapolation_slope_bounds is None
    finally:
        ac.Config.extrapolation_slope_bounds = previous

    assert len(images) == 1
    values = images[0].spectral_dist
    assert np.isfinite(values).all()
    assert float(values.max()) < 1e3

def test_changing_bounds_reuses_cached_cube(tmp_path: Path):
    path = tmp_path / 'cache.fits'
    wavelength_nm = 475.0 + np.arange(86) * 5.0
    data = np.ones((wavelength_nm.size, 3, 3), dtype=np.float64)
    data[:, 1, 1] = 0.0
    data[:3, 1, 1] = [1.0, 0.1, 1e-20]
    _write_cube(path, wavelength_nm, data)

    images: list[ac.ColorImage] = []

    def log(_message: str, payload: object = None) -> None:
        if isinstance(payload, ac.ColorImage):
            images.append(payload)

    ii.cube_reader.cache_clear()
    try:
        for bounds in (ip.DEFAULT_EXTRAPOLATION_SLOPE_BOUNDS, (-1., 1.)):
            ip.image_parser(
                image_mode=2,
                preview_flag=False,
                px_lower_limit=256 * 128,
                px_upper_limit=1_000_000,
                single_file=str(path),
                files=[],
                filters=[],
                formulas=[],
                sun_divide=False,
                sun_multiply=False,
                photons=False,
                upscale=False,
                log=log,
                extrapolation_slope_bounds=bounds,
            )
        info = ii.cube_reader.cache_info()
        assert info.misses == 1
        assert info.hits == 1
        assert not np.allclose(images[0].spectral_dist, images[1].spectral_dist)
    finally:
        ii.cube_reader.cache_clear()
