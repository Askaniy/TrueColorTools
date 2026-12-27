""" Cached access to the fonts bundled with the application. """

from functools import lru_cache
from pathlib import Path

from PIL import ImageFont

FONT_DIR = Path(__file__).parent / 'fonts'

# Keep the BASIC layout engine for all bundled fonts, as in the table renderer:
# see https://github.com/python-pillow/Pillow/issues/7765
LAYOUT_ENGINE = ImageFont.Layout.BASIC


@lru_cache(maxsize=64)
def get_font(filename: str, size: int) -> ImageFont.FreeTypeFont:
    """ Loads and caches a bundled font at the requested pixel size. """
    return ImageFont.truetype(
        str(FONT_DIR / filename),
        size,
        layout_engine=LAYOUT_ENGINE,
    )
