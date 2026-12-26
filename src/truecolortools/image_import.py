""" Responsible for converting image data into a working form. """

from collections.abc import Sequence
from functools import lru_cache
from pathlib import Path
from typing import Any, cast

import astropy.units as u
import numpy as np
from astropy.io import fits
from PIL import Image

from truecolortools.data_import import convert_units

MUSE_GAP_MIN_CHANNELS = 32
MUSE_GAP_SAMPLE_ROWS = 8


def wavelength_nm_from_header(header: Any) -> np.ndarray:
    """ Builds the spectral axis in nanometers from a FITS WCS header """
    missing = [key for key in ('NAXIS3', 'CRVAL3') if key not in header]
    if missing:
        raise ValueError(f'Missing required FITS WCS keys: {", ".join(missing)}')
    if 'CD3_3' in header:
        step = float(header['CD3_3'])
    elif 'CDELT3' in header:
        step = float(header['CDELT3'])
    else:
        raise ValueError('FITS WCS header must contain CD3_3 or CDELT3')
    if step <= 0:
        raise ValueError('Spectral axis step must be positive')
    n_wave = int(header['NAXIS3'])
    wave = (
        float(header['CRVAL3'])
        + (np.arange(n_wave) + 1.0 - float(header.get('CRPIX3', 1.0))) * step
    )
    unit = str(header.get('CUNIT3', 'Angstrom')).strip() or 'Angstrom'
    return convert_units(wave, unit, u.nm)


def muse_gap_keep_mask(
    wavelength_nm: np.ndarray,
    spectral_dist: Any,
    header: Any,
) -> np.ndarray:
    """
    Returns a keep mask for empty MUSE gap channels detected on sampled rows.

    `spectral_dist` has FITS cube orientation (wavelength, height, width) and
    may be a FITS data array or a spatial sample; only sampled rows are read.
    """
    keep = np.ones(wavelength_nm.size, dtype=bool)
    instrument = str(header.get('INSTRUME', '')).strip().upper()
    if instrument != 'MUSE':
        return keep
    shape = spectral_dist.shape
    if len(shape) != 3 or shape[0] != wavelength_nm.size:
        raise ValueError('MUSE cube data must have shape (wavelength, height, width)')
    height = int(shape[1])
    if height == 0:
        return keep
    row_step = max(1, height // MUSE_GAP_SAMPLE_ROWS)
    usable_counts = np.zeros(wavelength_nm.size, dtype=np.int64)
    for row in range(0, height, row_step):
        sample = np.asarray(spectral_dist[:, row, :])
        usable = np.isfinite(sample) & (sample != 0)
        usable_counts += np.sum(usable, axis=1, dtype=np.int64)
    if not np.any(usable_counts):
        raise ValueError('MUSE cube contains no usable spectral data')
    threshold = 0.25 * float(np.median(usable_counts))
    low_coverage = usable_counts < threshold
    best_start = best_end = 0
    start: int | None = None
    for index, is_low in enumerate(low_coverage.tolist()):
        if is_low and start is None:
            start = index
        elif not is_low and start is not None:
            if index - start > best_end - best_start:
                best_start, best_end = start, index
            start = None
    if start is not None and wavelength_nm.size - start > best_end - best_start:
        best_start, best_end = start, wavelength_nm.size
    if best_end - best_start >= MUSE_GAP_MIN_CHANNELS:
        keep[best_start:best_end] = False
    return keep


@lru_cache(maxsize=1)
def cube_reader(file: str) -> tuple[np.ndarray, np.ndarray]:
    """ Imports spectral data from the spectral cube in FITS format """
    with fits.open(file) as hdul:
        if 'SCI' in hdul and 'WAVELENGTH' in hdul:
            hdu = cast(Any, hdul['SCI'])
            nm = np.array(cast(Any, hdul['WAVELENGTH']).data)
        elif 'DATA' in hdul:
            hdu = cast(Any, hdul['DATA'])
            nm = wavelength_nm_from_header(hdu.header)
        else:
            raise ValueError("FITS cube must contain 'SCI' + 'WAVELENGTH' or 'DATA'")
        data = cast(Any, hdu.data)
        keep = muse_gap_keep_mask(nm, data, cast(Any, hdul[0]).header)
        br = np.array(data).transpose((0, 2, 1))
        if not np.all(keep):
            nm = nm[keep]
            br = br[keep]
    return nm, br

@lru_cache(maxsize=8)
def cached_open(file: str):
    """ Increases the speed of image reloading """
    if file.split('.')[-1].lower() in ('fts', 'fit', 'fits'):
        # FITS is tested only with OPAL formatting
        with fits.open(file) as hdul:
            #hdul.info()
            #print(repr(hdul[0].header))
            array = cast(Any, hdul[0]).data
        return Image.fromarray(array)
    else:
        return Image.open(file)

def rgb_reader(file: str, formulas: list[str] | None = None) -> np.ndarray:
    """ Imports spectral data from a RGB image """
    img = cached_open(file)
    img = img.convert(to_supported_mode(img.mode))
    br = np.transpose(img2array(img).astype('float64') / color_depth(img.mode))[::-1]
    if formulas is not None:
        br[0] = eval(formulas[0], {'x': br[0]})
        br[1] = eval(formulas[1], {'x': br[1]})
        br[2] = eval(formulas[2], {'x': br[2]})
    return br

@lru_cache(maxsize=1)
def bw_reader(file: str) -> np.ndarray:
    """ Imports spectral data from a black and white image """
    img = cached_open(file)
    img = img.convert(to_supported_mode(img.mode))
    br = img2array(img).astype('float64') / color_depth(img.mode)
    br = br.transpose()
    if br.ndim == 3:
        print(f'# Note for the image "{Path(file).name}"')
        print('- This is a multi-channel image, but should be single-channel. The brightest channel is extracted.')
        br = br[np.argmax(br.sum(axis=(1,2)))]
    return br

def bw_list_reader(files: Sequence[str], formulas: list[str] | None = None) -> np.ndarray:
    """ Imports and combines the list of black and white images into one array """
    if formulas is None:
        br = [bw_reader(file) for file in files]
    else:
        br = [eval(formula, {'x': bw_reader(file)}) for file, formula in zip(files, formulas)]
    return np.stack(br)

def to_supported_mode(mode: str):
    """ Corresponds the image mode of the Pillow library and supported one """
    # https://pillow.readthedocs.io/en/latest/handbook/concepts.html#concept-modes
    match mode:
        case 'P' | 'RGB' | 'RGBX' | 'CMYK' | 'YCbCr' | 'LAB' | 'HSV':
            # 8-bit int color
            return 'RGB'
        case 'PA' | 'RGBA' | 'RGBa':
            # 8-bit int color with alpha channel
            return 'RGB' # return 'RGBA' for alpha channel support
        case 'L':
            # 8-bit int grayscale
            return 'L'
        case 'La' | 'LA':
            # 8-bit int grayscale with alpha channel
            return 'L' # return 'LA' for alpha channel support
        case 'I' | 'I;16' | 'I;16L' | 'I;16B' | 'I;16N':
            # 32-bit int grayscale
            return 'I'
        case 'F':
            # 32-bit float grayscale
            return 'F'
        case _:
            print(f'Mode {mode} is not recognized. Would be processed as RGB image.')
            return 'RGB'

def color_depth(mode: str):
    """ Corresponds the image mode of the Pillow library and its bit depth """
    match mode:
        case 'RGB' | 'RGBA' | 'L' | 'LA':
            # 8-bit int
            return 255
        case 'I':
            # 32-bit int
            return 65535
        case 'F':
            # 32-bit float
            return 1
        case _:
            print(f'Mode {mode} is not supported. Would be processed as 8-bit image.')
            return 255

def img2array(img: Image.Image):
    """
    Converting a Pillow image to a numpy array
    1.5-2.5 times faster than np.array() and np.asarray()
    Based on https://habr.com/ru/articles/545850/
    """
    img.load()
    e = Image._getencoder(img.mode, 'raw', img.mode)
    e.setimage(img.im, None)
    shape, type_str = Image._conv_type_shape(img)
    data = np.empty(shape, dtype=np.dtype(type_str))
    mem = data.data.cast('B', (data.data.nbytes,))
    bufsize, s, offset = 65536, 0, 0
    while not s:
        _, s, d = e.encode(bufsize)
        mem[offset:offset + len(d)] = d
        offset += len(d)
    if s < 0:
        raise RuntimeError(f'encoder error {s} in tobytes')
    return data
