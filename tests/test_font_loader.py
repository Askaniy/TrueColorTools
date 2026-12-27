""" Tests for cached access to the bundled fonts. """

from PIL import ImageFont

from truecolortools.font_loader import FONT_DIR, LAYOUT_ENGINE, get_font


def test_get_font_loads_bundled_font_with_basic_engine():
    get_font.cache_clear()
    font = get_font('FiraSans-Bold.ttf', 20)
    assert font.size == 20
    assert str(font.path) == str(FONT_DIR / 'FiraSans-Bold.ttf')
    assert LAYOUT_ENGINE == ImageFont.Layout.BASIC
    assert font.layout_engine == ImageFont.Layout.BASIC
    assert get_font('FiraSans-Bold.ttf', 20) is font
    assert get_font('FiraSans-Bold.ttf', 21) is not font
    get_font.cache_clear()
