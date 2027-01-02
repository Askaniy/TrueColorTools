""" Cached access to the bundled fonts and their glyph coverage. """

from functools import lru_cache
from pathlib import Path
from typing import Literal

import numpy as np
from PIL import ImageFont, features

FONT_DIR = Path(__file__).parent / 'fonts'

# Keep BASIC for text covered by Fira Sans to avoid the RAQM glyph spacing
# issue (see https://github.com/python-pillow/Pillow/issues/7765). FiraGO
# covers additional scripts and needs RAQM for shaping and bidi layout.
LAYOUT_ENGINE = ImageFont.Layout.BASIC
FALLBACK_LAYOUT_ENGINE = (
    ImageFont.Layout.RAQM if features.check('raqm') else LAYOUT_ENGINE
)

type FontStyle = Literal[
    'normal_bold',
    'condensed_bold',
    'condensed_regular',
    'extra_condensed_regular',
    'extra_condensed_light',
]

# Font filename per style: (Fira Sans, FiraGO fallback). FiraGO keeps the Fira
# Sans Latin metrics and adds scripts absent from Fira Sans; the condensed Fira
# Sans variants remain for tables where narrower text fits the layout.
FONT_FILES: dict[FontStyle, tuple[str, str]] = {
    # FiraSans-Bold.ttf is entirely superseded by FiraGO-Bold.ttf, but was
    # not removed due to minor stylistic differences across all characters
    # (the latter lacks the bevels on vertical lines).
    'normal_bold': ('FiraSans-Bold.ttf', 'FiraGO-Bold.ttf'),
    'condensed_bold': (
        'FiraSansCondensed-Bold.ttf', 'FiraGO-Bold.ttf'
    ),
    'condensed_regular': (
        'FiraSansCondensed-Regular.ttf', 'FiraGO-Regular.ttf',
    ),
    'extra_condensed_regular': (
        'FiraSansExtraCondensed-Regular.ttf', 'FiraGO-Regular.ttf',
    ),
    'extra_condensed_light': (
        'FiraSansExtraCondensed-Light.ttf', 'FiraGO-Light.ttf',
    ),
}

# All Fira Sans styles have the same cmap, so one reference file is enough for
# coverage checks. Glyph coverage is probed with Pillow masks cached per char.
PRIMARY_FONT = FONT_FILES['normal_bold'][0]
COVERAGE_FONT_SIZE = 32
MISSING_CODEPOINT = '\U0010FFFF'


@lru_cache(maxsize=128)
def get_font(
    filename: str, size: int,
    layout_engine: ImageFont.Layout = LAYOUT_ENGINE,
) -> ImageFont.FreeTypeFont:
    """ Loads and caches a bundled font at the requested pixel size. """
    return ImageFont.truetype(
        str(FONT_DIR / filename),
        size,
        layout_engine=layout_engine,
    )


@lru_cache(maxsize=8)
def _notdef_mask(filename: str) -> bytes:
    font = get_font(filename, COVERAGE_FONT_SIZE)
    return np.asarray(font.getmask(MISSING_CODEPOINT)).tobytes()


@lru_cache(maxsize=4096)
def _font_has_glyph(filename: str, char: str) -> bool:
    font = get_font(filename, COVERAGE_FONT_SIZE)
    mask = np.asarray(font.getmask(char))
    return mask.tobytes() != _notdef_mask(filename)


def needs_fallback(*texts: str) -> bool:
    """ Returns whether any of the texts needs a glyph missing from Fira Sans. """
    return any(
        not char.isspace() and not _font_has_glyph(PRIMARY_FONT, char)
        for text in texts
        for char in text
    )


def get_style_font(
    style: FontStyle, size: int, *, fallback: bool = False,
) -> ImageFont.FreeTypeFont:
    """ Loads a bundled font for a style, using FiraGO as fallback. """
    sans_filename, fallback_filename = FONT_FILES[style]
    if fallback:
        return get_font(fallback_filename, size, FALLBACK_LAYOUT_ENGINE)
    return get_font(sans_filename, size, LAYOUT_ENGINE)
