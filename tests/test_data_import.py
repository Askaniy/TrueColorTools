""" Tests for reading spectra from files. """

import numpy as np
import pytest
from astropy.io import fits

from truecolortools.data_import import fits_reader


def write_spectrum(path, crpix1=None):
    header = fits.Header()
    header['CRVAL1'] = 4000.0
    header['CDELT1'] = 2.0
    header['CUNIT1'] = 'Angstrom'
    if crpix1 is not None:
        header['CRPIX1'] = crpix1
    flux = np.arange(5, dtype='float32') + 10
    fits.PrimaryHDU(flux, header=header).writeto(path)
    return flux


@pytest.mark.parametrize(
    ('crpix1', 'first_wavelength_nm'),
    [
        (None, 400.0),  # no reference pixel given: the first pixel is at CRVAL1
        (1.0, 400.0),
        (3.0, 399.6),
    ],
)
def test_fits_reader_linear_wavelength_axis(tmp_path, crpix1, first_wavelength_nm):
    file = tmp_path / 'spectrum.fits'
    flux = write_spectrum(file, crpix1)
    nm, br, std = fits_reader(str(file), '')
    np.testing.assert_allclose(nm, first_wavelength_nm + 0.2 * np.arange(5))
    np.testing.assert_allclose(br, flux)
    assert std is None
