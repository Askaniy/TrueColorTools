"""Tests for FITS spectral cube import, including VLT/MUSE ADP cubes."""

from pathlib import Path

import numpy as np
import pytest
from astropy.io import fits

import truecolortools.image_import as ii


def test_cube_reader_keeps_sci_wavelength_cube(tmp_path: Path):
    path = tmp_path / 'stis.fits'
    wavelength_nm = 300.0 + np.arange(10, dtype=np.float32) * 5.0
    data = np.arange(10 * 6 * 5, dtype=np.float32).reshape(10, 6, 5)
    primary = fits.PrimaryHDU()
    primary.header['INSTRUME'] = 'STIS'
    fits.HDUList([
        primary,
        fits.ImageHDU(data=data, name='SCI'),
        fits.ImageHDU(data=wavelength_nm, name='WAVELENGTH'),
    ]).writeto(path)

    nm, br = ii.cube_reader(str(path))

    np.testing.assert_array_equal(nm, wavelength_nm)
    np.testing.assert_array_equal(br, data.transpose(0, 2, 1))


def test_cube_reader_reads_data_extension_with_header_wavelength(tmp_path: Path):
    path = tmp_path / 'muse.fits'
    data = np.arange(1, 5 * 3 * 4 + 1, dtype=np.float32).reshape(5, 3, 4)
    primary = fits.PrimaryHDU()
    primary.header['INSTRUME'] = 'MUSE'
    data_hdu = fits.ImageHDU(data=data, name='DATA')
    data_hdu.header['CTYPE3'] = 'AWAV'
    data_hdu.header['CRVAL3'] = 5000.0
    data_hdu.header['CD3_3'] = 50.0
    data_hdu.header['CRPIX3'] = 1.0
    data_hdu.header['CUNIT3'] = 'angstrom'
    fits.HDUList([primary, data_hdu]).writeto(path)

    nm, br = ii.cube_reader(str(path))

    np.testing.assert_allclose(nm, [500.0, 505.0, 510.0, 515.0, 520.0])
    assert br.shape == (5, 4, 3)
    np.testing.assert_array_equal(br, data.transpose(0, 2, 1))


def test_cube_reader_removes_muse_gap_channels(tmp_path: Path):
    path = tmp_path / 'muse_gap.fits'
    wavelength_nm = 500.0 + np.arange(120) * 0.5
    data = np.arange(1, 120 * 2 * 3 + 1, dtype=np.float32).reshape(120, 2, 3)
    gap = (wavelength_nm >= 530.0) & (wavelength_nm <= 547.0)
    data[gap] = np.nan
    primary = fits.PrimaryHDU()
    primary.header['INSTRUME'] = 'MUSE'
    data_hdu = fits.ImageHDU(data=data, name='DATA')
    data_hdu.header['CTYPE3'] = 'AWAV'
    data_hdu.header['CRVAL3'] = 5000.0
    data_hdu.header['CD3_3'] = 5.0
    data_hdu.header['CRPIX3'] = 1.0
    data_hdu.header['CUNIT3'] = 'Angstrom'
    fits.HDUList([primary, data_hdu]).writeto(path)

    nm, br = ii.cube_reader(str(path))

    kept = ~gap
    np.testing.assert_allclose(nm, wavelength_nm[kept])
    assert br.shape == (int(kept.sum()), 3, 2)
    np.testing.assert_array_equal(br, data[kept].transpose(0, 2, 1))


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
