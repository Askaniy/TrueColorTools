""" Tests for cached access to the bundled fonts. """

from pathlib import Path

from PIL import ImageFont, features

from truecolortools.font_loader import (
    FONT_DIR,
    LAYOUT_ENGINE,
    get_font,
    get_style_font,
    needs_fallback,
)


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


def test_needs_fallback():
    assert not needs_fallback('Earth')
    assert not needs_fallback('Земля')
    assert not needs_fallback('Γη')
    assert needs_fallback('الأرض')
    assert needs_fallback('61 الدجاجة A')
    assert needs_fallback('שלום')
    assert needs_fallback('नमस्ते')
    assert needs_fallback('ไทย')
    assert needs_fallback('ქართული')
    assert needs_fallback('A ↔ B')
    assert needs_fallback('Earth', 'שלום')
    assert not needs_fallback('Earth', 'Земля')


def test_style_fonts_select_firago_and_raqm_for_fallback():
    sans = get_style_font('normal_bold', 20)
    assert Path(str(sans.path)).name == 'FiraSans-Bold.ttf'
    assert sans.layout_engine == LAYOUT_ENGINE

    fallback = get_style_font('normal_bold', 20, fallback=True)
    assert Path(str(fallback.path)).name == 'FiraGO-Bold.ttf'
    if features.check('raqm'):
        assert fallback.layout_engine == ImageFont.Layout.RAQM
    for style in (
        'condensed_bold', 'condensed_regular', 'extra_condensed_regular',
        'extra_condensed_light',
    ):
        style_font = get_style_font(style, 20, fallback=True)
        assert Path(str(style_font.path)).name.startswith('FiraGO-')
        assert style_font.layout_engine == fallback.layout_engine
