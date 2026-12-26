"""Tests for FITS spectral cube import, including VLT/MUSE ADP cubes."""

import warnings
from pathlib import Path

import astrocolor as ac
import numpy as np
import pytest
from astrocolor.errors import NonFiniteValuesWarning
from astropy.io import fits

import truecolortools.image_import as ii


def _write_cube(
    path: Path,
    wavelength_nm: np.ndarray,
    data: np.ndarray,
    *,
    instrument: str = 'STIS',
    header_wavelength: bool = False,
) -> None:
    primary = fits.PrimaryHDU()
    primary.header['INSTRUME'] = instrument
    if header_wavelength:
        data_hdu = fits.ImageHDU(data=data, name='DATA')
        data_hdu.header['CTYPE3'] = 'AWAV'
        data_hdu.header['CRVAL3'] = float(wavelength_nm[0]) * 10.0
        data_hdu.header['CD3_3'] = float(wavelength_nm[1] - wavelength_nm[0]) * 10.0
        data_hdu.header['CRPIX3'] = 1.0
        data_hdu.header['CUNIT3'] = 'Angstrom'
        hdus = [primary, data_hdu]
    else:
        hdus = [
            primary,
            fits.ImageHDU(data=data, name='SCI'),
            fits.ImageHDU(data=wavelength_nm, name='WAVELENGTH'),
        ]
    fits.HDUList(hdus).writeto(path)


def _read_cube(path: Path) -> tuple[np.ndarray, np.ndarray]:
    cube = ii.cube_reader(str(path))
    assert isinstance(cube, ac.SpectralCube)
    return cube.wavelength_nm, cube.spectral_dist


def _expected_cube(wavelength_nm: np.ndarray, data: np.ndarray) -> ac.SpectralCube:
    with warnings.catch_warnings():
        warnings.simplefilter('ignore', NonFiniteValuesWarning)
        return ac.SpectralCube(wavelength_nm, data)


def test_cube_reader_keeps_sci_wavelength_cube(tmp_path: Path):
    path = tmp_path / 'stis.fits'
    height = ii.CUBE_STRIP_ROWS + 3
    wavelength_nm = 300.0 + np.arange(10, dtype=np.float32) * 5.0
    data = np.arange(10 * height * 5, dtype=np.float32).reshape(10, height, 5)
    _write_cube(path, wavelength_nm, data)

    nm, br = _read_cube(path)

    np.testing.assert_array_equal(nm, wavelength_nm)
    np.testing.assert_array_equal(br, data.transpose(0, 2, 1))


def test_cube_reader_reads_data_extension_with_header_wavelength(tmp_path: Path):
    path = tmp_path / 'muse.fits'
    height = ii.CUBE_STRIP_ROWS + 3
    wavelength_nm = 500.0 + np.arange(5) * 5.0
    data = np.arange(1, 5 * height * 4 + 1, dtype=np.float32).reshape(5, height, 4)
    _write_cube(
        path, wavelength_nm, data,
        instrument='MUSE', header_wavelength=True,
    )

    nm, br = _read_cube(path)

    np.testing.assert_allclose(nm, wavelength_nm)
    assert br.shape == (5, 4, height)
    np.testing.assert_array_equal(br, data.transpose(0, 2, 1)[:, :, ::-1])


def test_visible_keep_mask():
    visible = ac.visible_range
    dense = 300.0 + np.arange(1401) * 0.5
    keep = ii.visible_keep_mask(dense)
    assert not keep[0]
    assert not keep[-1]
    assert np.all(keep[(dense >= visible[0]) & (dense <= visible[-1])])

    input_step = 0.5
    pad = float(visible[1] - visible[0]) / 2 + input_step
    partial = 475.0 + np.arange(931) * input_step
    partial_keep = ii.visible_keep_mask(partial)
    assert partial_keep[0]
    assert np.all(partial_keep[(partial >= visible[0]) & (partial <= visible[-1])])
    assert np.any(partial_keep[partial == visible[-1] + pad])
    assert not np.any(partial_keep[partial > visible[-1] + pad])

    partial_left = 300.0 + np.arange(701) * input_step
    left_keep = ii.visible_keep_mask(partial_left)
    assert not left_keep[0]
    assert np.any(left_keep[partial_left == visible[0] - pad])
    assert not np.any(left_keep[partial_left < visible[0] - pad])
    assert left_keep[-1]

    coarse = np.array([100.0, 500.0, 900.0])
    assert np.all(ii.visible_keep_mask(coarse))
    outside = 100.0 + np.arange(401) * 0.5
    assert np.all(ii.visible_keep_mask(outside))
    short = np.array([355.0, 357.5, 360.0])
    assert np.all(ii.visible_keep_mask(short))
    narrow = 350.0 + np.arange(21) * 0.5
    assert np.all(ii.visible_keep_mask(narrow))
    equal_step = 354.0 + np.arange(100) * 5.0
    assert np.all(ii.visible_keep_mask(equal_step))
    nonfinite = dense.copy()
    nonfinite[10] = np.nan
    assert np.all(ii.visible_keep_mask(nonfinite))
    assert np.all(ii.visible_keep_mask(dense[::-1]))


def test_cube_reader_clips_dense_cube_to_visible_range(tmp_path: Path):
    path = tmp_path / 'stis_wide.fits'
    height = ii.CUBE_STRIP_ROWS + 1
    wavelength_nm = 300.0 + np.arange(1401) * 0.5
    data = np.arange(1, 1401 * height * 2 + 1, dtype=np.float32).reshape(1401, height, 2)
    _write_cube(path, wavelength_nm, data)

    expected = ac.SpectralCube(wavelength_nm, data.transpose(0, 2, 1))
    visible = (
        (expected.wavelength_nm >= ac.visible_range[0])
        & (expected.wavelength_nm <= ac.visible_range[-1])
    )
    nm, br = _read_cube(path)

    np.testing.assert_array_equal(nm, expected.wavelength_nm[visible])
    np.testing.assert_allclose(br, expected.spectral_dist[visible])


def test_cube_reader_keeps_equal_step_off_grid_cube(tmp_path: Path):
    path = tmp_path / 'stis_equal_step.fits'
    height = ii.CUBE_STRIP_ROWS + 1
    wavelength_nm = 354.0 + np.arange(100) * 5.0
    data = np.arange(1, 100 * height * 2 + 1, dtype=np.float32).reshape(100, height, 2)
    _write_cube(path, wavelength_nm, data)

    expected = ac.SpectralCube(wavelength_nm, data.transpose(0, 2, 1))
    nm, br = _read_cube(path)

    np.testing.assert_array_equal(nm, expected.wavelength_nm)
    np.testing.assert_allclose(br, expected.spectral_dist)


def test_cube_reader_bins_dense_non_muse_cube(tmp_path: Path):
    path = tmp_path / 'stis_dense.fits'
    height = ii.CUBE_STRIP_ROWS + 1
    wavelength_nm = 500.0 + np.arange(60) * 0.5
    data = np.arange(1, 60 * height * 2 + 1, dtype=np.float32).reshape(60, height, 2)
    _write_cube(path, wavelength_nm, data)

    expected = ac.SpectralCube(wavelength_nm, data.transpose(0, 2, 1))
    nm, br = _read_cube(path)

    np.testing.assert_array_equal(nm, expected.wavelength_nm)
    np.testing.assert_allclose(br, expected.spectral_dist)


def test_cube_reader_removes_muse_gap_before_binning(tmp_path: Path):
    path = tmp_path / 'muse_gap.fits'
    height = ii.CUBE_STRIP_ROWS + 1
    wavelength_nm = 500.0 + np.arange(120) * 0.5
    data = np.arange(1, 120 * height * 3 + 1, dtype=np.float32).reshape(120, height, 3)
    gap = (wavelength_nm >= 530.0) & (wavelength_nm <= 547.0)
    data[gap] = np.nan
    _write_cube(
        path, wavelength_nm, data,
        instrument='MUSE', header_wavelength=True,
    )

    kept = ~gap
    expected = ac.SpectralCube(
        wavelength_nm[kept],
        data[kept].transpose((0, 2, 1))[:, :, ::-1],
    )
    nm, br = _read_cube(path)

    np.testing.assert_array_equal(nm, expected.wavelength_nm)
    np.testing.assert_allclose(br, expected.spectral_dist)


def test_cube_reader_rejects_inconsistent_strip_wavelengths(tmp_path: Path, monkeypatch):
    path = tmp_path / 'two_strips.fits'
    height = ii.CUBE_STRIP_ROWS + 1
    wavelength_nm = 300.0 + np.arange(4, dtype=np.float32) * 5.0
    data = np.ones((4, height, 2), dtype=np.float32)
    _write_cube(path, wavelength_nm, data)

    calls = [0]

    class FakeCube:
        def __init__(self, wave, values, name=None):
            self.wavelength_nm = np.asarray(wave) + calls[0]
            self.spectral_dist = np.zeros(
                (self.wavelength_nm.size, values.shape[1], values.shape[2])
            )
            calls[0] += 1

    monkeypatch.setattr(ii.ac, 'SpectralCube', FakeCube)
    with pytest.raises(ValueError, match='inconsistent binned wavelength grids'):
        ii.cube_reader(str(path))


def test_cube_reader_zeros_strip_local_nonfinite_slice(tmp_path: Path):
    path = tmp_path / 'stis_strip_nan.fits'
    height = ii.CUBE_STRIP_ROWS + 1
    wavelength_nm = 500.0 + np.arange(4, dtype=np.float32) * 5.0
    data = np.ones((4, height, 2), dtype=np.float32)
    data[1, -1, :] = np.nan
    _write_cube(path, wavelength_nm, data)

    expected = _expected_cube(wavelength_nm, data.transpose(0, 2, 1))
    nm, br = _read_cube(path)

    np.testing.assert_array_equal(nm, expected.wavelength_nm)
    np.testing.assert_allclose(br, expected.spectral_dist)


def test_cube_reader_removes_globally_nonfinite_slice(tmp_path: Path):
    path = tmp_path / 'stis_global_nan.fits'
    height = ii.CUBE_STRIP_ROWS + 1
    wavelength_nm = 500.0 + np.arange(4, dtype=np.float32) * 5.0
    data = np.ones((4, height, 2), dtype=np.float32)
    data[2] = np.nan
    _write_cube(path, wavelength_nm, data)

    expected = _expected_cube(wavelength_nm, data.transpose(0, 2, 1))
    nm, br = _read_cube(path)

    np.testing.assert_array_equal(nm, expected.wavelength_nm)
    np.testing.assert_allclose(br, expected.spectral_dist)


def test_cube_reader_ignores_nonfinite_warnings(tmp_path: Path):
    path = tmp_path / 'muse_nonfinite.fits'
    wavelength_nm = 500.0 + np.arange(4) * 5.0
    data = np.ones((4, 2, 2), dtype=np.float32)
    data[1, 0, 0] = np.nan
    _write_cube(
        path, wavelength_nm, data,
        instrument='MUSE', header_wavelength=True,
    )

    with warnings.catch_warnings(record=True) as caught:
        warnings.simplefilter('always')
        _, br = _read_cube(path)

    assert not any(issubclass(w.category, NonFiniteValuesWarning) for w in caught)
    assert np.isfinite(br).all()


def test_cube_reader_rejects_unknown_extensions(tmp_path: Path):
    path = tmp_path / 'unknown.fits'
    fits.HDUList([fits.PrimaryHDU(np.ones((2, 2, 2)))]).writeto(path)

    with pytest.raises(ValueError, match='SCI.*WAVELENGTH.*DATA'):
        ii.cube_reader(str(path))


def test_wavelength_nm_from_header_uses_cdelt3_and_crpix():
    header = fits.Header({
        'NAXIS3': 3,
        'CRVAL3': 5000.0,
        'CDELT3': 20.0,
        'CRPIX3': 2.0,
        'CUNIT3': 'Angstrom',
    })

    np.testing.assert_allclose(
        ii.wavelength_nm_from_header(header),
        [498.0, 500.0, 502.0],
    )


def test_wavelength_nm_from_header_prefers_cd3_3():
    header = fits.Header({
        'NAXIS3': 2,
        'CRVAL3': 5000.0,
        'CD3_3': 50.0,
        'CDELT3': 999.0,
        'CUNIT3': 'Angstrom',
    })

    np.testing.assert_allclose(
        ii.wavelength_nm_from_header(header),
        [500.0, 505.0],
    )


def test_wavelength_nm_from_header_converts_units():
    header = fits.Header({
        'NAXIS3': 2,
        'CRVAL3': 0.5,
        'CD3_3': 0.005,
        'CUNIT3': 'um',
    })

    np.testing.assert_allclose(
        ii.wavelength_nm_from_header(header),
        [500.0, 505.0],
    )


def test_wavelength_nm_from_header_rejects_missing_step():
    header = fits.Header({
        'NAXIS3': 2,
        'CRVAL3': 5000.0,
        'CUNIT3': 'Angstrom',
    })

    with pytest.raises(ValueError, match='CD3_3 or CDELT3'):
        ii.wavelength_nm_from_header(header)


def test_wavelength_nm_from_header_rejects_missing_required_keys():
    header = fits.Header({'CRVAL3': 5000.0, 'CD3_3': 50.0})

    with pytest.raises(ValueError, match='NAXIS3'):
        ii.wavelength_nm_from_header(header)


def test_wavelength_nm_from_header_rejects_non_positive_step():
    header = fits.Header({
        'NAXIS3': 2,
        'CRVAL3': 5000.0,
        'CD3_3': 0.0,
        'CUNIT3': 'Angstrom',
    })

    with pytest.raises(ValueError, match='positive'):
        ii.wavelength_nm_from_header(header)


def test_muse_gap_keep_mask_drops_only_long_empty_span():
    wavelength_nm = np.arange(570.0, 650.0, 0.5)
    spectral_dist = np.ones((wavelength_nm.size, 4, 4))
    gap = (wavelength_nm >= 600.0) & (wavelength_nm <= 620.0)
    spectral_dist[gap] = np.nan
    spectral_dist[(wavelength_nm >= 610.0) & (wavelength_nm <= 615.0)] = 0.0

    first_gap = np.flatnonzero(gap)[0]
    spectral_dist[first_gap] = np.nan
    spectral_dist[first_gap, 0, 0] = 1.0  # partially empty edge
    short_zero = (wavelength_nm >= 580.0) & (wavelength_nm <= 582.0)
    spectral_dist[short_zero] = 0.0

    keep = ii.muse_gap_keep_mask(
        wavelength_nm,
        spectral_dist,
        fits.Header({'INSTRUME': 'MUSE'}),
    )

    np.testing.assert_array_equal(keep, ~gap)
    assert keep[np.flatnonzero(short_zero)[0]]


def test_muse_gap_keep_mask_ignores_non_muse_cube():
    wavelength_nm = np.arange(570.0, 650.0, 0.5)
    spectral_dist = np.ones((wavelength_nm.size, 2, 2))
    spectral_dist[40:80] = np.nan

    keep = ii.muse_gap_keep_mask(
        wavelength_nm,
        spectral_dist,
        fits.Header({'INSTRUME': 'STIS'}),
    )

    assert np.all(keep)


def test_muse_gap_keep_mask_keeps_finite_cube():
    wavelength_nm = np.arange(570.0, 650.0, 0.5)
    spectral_dist = np.ones((wavelength_nm.size, 2, 2))

    keep = ii.muse_gap_keep_mask(
        wavelength_nm,
        spectral_dist,
        fits.Header({'INSTRUME': 'MUSE'}),
    )

    assert np.all(keep)


def test_muse_gap_keep_mask_rejects_empty_cube():
    wavelength_nm = np.arange(570.0, 590.0, 0.5)
    spectral_dist = np.full((wavelength_nm.size, 2, 2), np.nan)

    with pytest.raises(ValueError, match='no usable spectral data'):
        ii.muse_gap_keep_mask(
            wavelength_nm,
            spectral_dist,
            fits.Header({'INSTRUME': 'MUSE'}),
        )
