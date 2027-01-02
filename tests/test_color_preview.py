"""Tests for the color preview rasterizer."""

from dataclasses import replace
from io import BytesIO
from pathlib import Path

import astrocolor as ac
import numpy as np
from PIL import Image, ImageDraw, ImageFont, features

import truecolortools.color_preview as cp
from truecolortools.auxiliary import to_rgb_uint8

SIZE = cp.PREVIEW_SIZE
CHANNELS = cp.CHANNEL_COUNT
LIGHT_CENTER = np.array([188, 149, 124], dtype=np.uint8)
GRAY_SECTORS = np.full((cp.SECTOR_COUNT, CHANNELS), 120, dtype=np.uint8)


def _color_system() -> ac.ColorSystem:
    return ac.ColorSystem('sRGB', 'Illuminant E')


def _display_settings(maximize_brightness: bool = False) -> ac.DisplaySettings:
    return ac.DisplaySettings(
        color_system=_color_system(),
        gamma_correction=True,
        maximize_brightness=maximize_brightness,
    )


def _uncertain_color() -> ac.ColorPoint:
    return ac.ColorPoint(
        [0.5, 0.3, 0.2],
        uncertainty=np.diag([0.004, 0.003, 0.002]),
        color_system=_color_system(),
    )


def _rendered_rgb(
    color: ac.ColorPoint, settings: ac.DisplaySettings,
) -> np.ndarray:
    return to_rgb_uint8(color.render(settings)[0])


def _decode(data: bytes) -> np.ndarray:
    with Image.open(BytesIO(data)) as image:
        return np.asarray(image, dtype=np.uint8)


def _rgb_changed(first: np.ndarray, second: np.ndarray) -> np.ndarray:
    return np.any(first[..., :CHANNELS] != second[..., :CHANNELS], axis=2)


def _ring_sample(sector: int) -> tuple[int, int]:
    x, y = cp.SECTOR_LABEL_POSITIONS[sector]
    return round(x), round(y)


def test_preview_palette_uses_shared_brightness_scale():
    color = _uncertain_color()
    settings = _display_settings(maximize_brightness=True)
    center_rgb, error_rgbs, html = cp.preview_palette(color, settings)
    assert error_rgbs is not None
    assert html == color.to_html(settings)
    np.testing.assert_array_equal(
        center_rgb, _rendered_rgb(color, settings)
    )

    shared = replace(
        settings,
        maximize_brightness=False,
        scale_factor=settings.scale_factor / float(color.spectral_dist.max()),
    )
    error_colors = color.error_colors(sigma=cp.ERROR_SIGMA)
    assert error_colors is not None
    expected_errors = np.stack([
        _rendered_rgb(error_color, shared)
        for error_color in error_colors
    ])
    np.testing.assert_array_equal(error_rgbs, expected_errors)

    individually_scaled = np.stack([
        _rendered_rgb(error_color, settings)
        for error_color in error_colors
    ])
    assert not np.array_equal(error_rgbs, individually_scaled)


def test_preview_palette_skips_errors_for_negative_brightness():
    color = ac.ColorPoint(
        [-0.5, -0.6, -0.4],
        uncertainty=np.diag([0.01, 0.01, 0.01]),
        color_system=_color_system(),
    )
    settings = _display_settings(maximize_brightness=True)
    center_rgb, error_rgbs, html = cp.preview_palette(color, settings)
    assert error_rgbs is None
    assert html == color.to_html(settings)
    np.testing.assert_array_equal(
        center_rgb, _rendered_rgb(color, settings)
    )


def test_sector_order_matches_error_axes():
    errors = np.array([
        [198, 149, 124], [176, 149, 124],
        [188, 161, 124], [188, 136, 124],
        [188, 149, 136], [188, 149, 110],
    ], dtype=np.uint8)
    rgba = cp.build_color_preview(LIGHT_CENTER, errors, labels=False)
    for sector, error_index in enumerate(cp.SECTOR_ERROR_ORDER):
        x, y = _ring_sample(sector)
        np.testing.assert_array_equal(
            rgba[y, x, :CHANNELS], errors[error_index],
        )


def test_long_name_fits_inner_circle_with_errors():
    plain = cp.build_color_preview(
        LIGHT_CENTER, GRAY_SECTORS, labels=False
    )
    titled = cp.build_color_preview(
        LIGHT_CENTER,
        GRAY_SECTORS,
        name='2MASSW J0746425+200032',
        html='#bc957c',
        labels=False,
    )
    changed = _rgb_changed(titled, plain)
    top_columns = np.flatnonzero(changed[:SIZE // 2].any(axis=0))
    assert top_columns.size
    width = top_columns.max() - top_columns.min() + 1
    assert width <= 2. * cp.INNER_RADIUS


def test_text_contrast_uses_center_only():
    for center_value, expect_darker in ((200, True), (20, False)):
        center_rgb = np.full(CHANNELS, center_value, dtype=np.uint8)
        plain = cp.build_color_preview(
            center_rgb, GRAY_SECTORS, labels=False
        )
        labeled = cp.build_color_preview(center_rgb, GRAY_SECTORS)
        changed = _rgb_changed(labeled, plain)
        assert changed.any()
        before = plain[changed][:, :CHANNELS]
        after = labeled[changed][:, :CHANNELS]
        if expect_darker:
            assert np.all(after <= before) and np.any(after < before)
        else:
            assert np.all(after >= before) and np.any(after > before)


def test_name_is_opaque_and_secondary_text_is_translucent():
    plain = cp.build_color_preview(
        LIGHT_CENTER, GRAY_SECTORS, labels=False
    )
    decorated = cp.build_color_preview(
        LIGHT_CENTER, GRAY_SECTORS, name='Earth',
        html='#bc957c', labels=True,
    )
    changed = _rgb_changed(decorated, plain)
    np.testing.assert_array_equal(decorated[..., CHANNELS], plain[..., CHANNELS])

    yy, xx = np.indices((SIZE, SIZE))
    ring = np.hypot(xx - cp.CENTER, yy - cp.CENTER) > cp.INNER_RADIUS
    inner = ~ring

    # Sector labels and HTML text blend with the background instead of
    # overwriting it with opaque black.
    for region in (ring, inner & (yy > cp.CENTER)):
        assert changed[region].any()
        assert decorated[region][changed[region]][:, :CHANNELS].min() > 0

    # The name itself is opaque black on this light center.
    name_region = inner & (yy < cp.CENTER)
    assert changed[name_region].any()
    assert decorated[name_region][changed[name_region]][:, :CHANNELS].min() == 0


def test_integration_preview_with_uncertainty():
    color = _uncertain_color()
    settings = _display_settings()
    data = cp.render_color_preview(color, settings, 'Earth')
    assert data.startswith(b'\x89PNG\r\n\x1a\n')
    with Image.open(BytesIO(data)) as image:
        assert image.size == (SIZE, SIZE)
        assert image.mode == 'RGBA'
        pixels = np.asarray(image, dtype=np.uint8)
    np.testing.assert_array_equal(pixels[0, 0], np.zeros(CHANNELS + 1))

    # A point inside the inner disk and clear of the text keeps the center color.
    center_rgb, error_rgbs, _ = cp.preview_palette(color, settings)
    assert error_rgbs is not None
    sample_y = round(cp.CENTER - cp.INNER_RADIUS * 0.75)
    np.testing.assert_array_equal(
        pixels[sample_y, round(cp.CENTER)],
        (*center_rgb, cp.MAX_CHANNEL_VALUE),
    )
    plain_pixels = _decode(cp.render_color_preview(color, settings))
    assert _rgb_changed(pixels, plain_pixels).any()


def test_integration_preview_can_hide_uncertainty():
    color = _uncertain_color()
    settings = _display_settings()
    with_ring = _decode(cp.render_color_preview(color, settings, 'Earth'))
    no_ring = _decode(cp.render_color_preview(
        color, settings, 'Earth', show_uncertainty=False,
    ))
    center_rgb, error_rgbs, _ = cp.preview_palette(
        color, settings, show_errors=False,
    )
    assert error_rgbs is None
    x, y = _ring_sample(0)
    np.testing.assert_array_equal(
        no_ring[y, x], (*center_rgb, cp.MAX_CHANNEL_VALUE),
    )
    assert _rgb_changed(with_ring, no_ring).any()


def _glyph_pixels(font: ImageFont.FreeTypeFont, text: str) -> np.ndarray:
    image = Image.new('L', (80, 40), 0)
    ImageDraw.Draw(image).text((0, 0), text, font=font, fill=255)
    return np.asarray(image, dtype=np.uint8)


def test_arabic_name_uses_firago_with_shaping():
    font = cp._fit_name_font(
        ['أمالثيا:', 'الجانب المتأخر'], 2. * cp.INNER_RADIUS,
    )
    assert Path(str(font.path)).name == 'FiraGO-Bold.ttf'
    if features.check('raqm'):
        assert font.layout_engine == ImageFont.Layout.RAQM
    notdef = _glyph_pixels(font, '\U0010FFFF')
    glyph = _glyph_pixels(font, 'لا')
    assert glyph.any()
    assert not np.array_equal(glyph, notdef)


def test_fallback_scripts_use_firago():
    for text in ('61 الدجاجة A:', 'שלום', 'A ↔ B'):
        font = cp._fit_name_font([text], 2. * cp.INNER_RADIUS)
        assert Path(str(font.path)).name == 'FiraGO-Bold.ttf'


def test_arabic_name_and_note_fit_inner_circle():
    color = _uncertain_color()
    settings = _display_settings()
    center_rgb, error_rgbs, html = cp.preview_palette(color, settings)
    plain = cp.build_color_preview(center_rgb, error_rgbs, labels=False)
    titled = cp.build_color_preview(
        center_rgb, error_rgbs, 'أمالثيا', 'الجانب المتأخر',
        html=html, labels=False,
    )
    changed = _rgb_changed(titled, plain)
    top_columns = np.flatnonzero(changed[:SIZE // 2].any(axis=0))
    assert top_columns.size
    width = top_columns.max() - top_columns.min() + 1
    assert width <= 2. * cp.INNER_RADIUS


def test_integration_preview_without_uncertainty_long_name():
    name = '2MASSW J0746425+200032'
    note = 'Trailing side'
    color = ac.ColorPoint([0.18, 0.22, 0.28], color_system=_color_system())
    settings = _display_settings()
    pixels = _decode(cp.render_color_preview(color, settings, name, note))
    assert pixels.shape == (SIZE, SIZE, CHANNELS + 1)
    np.testing.assert_array_equal(pixels[0, 0], np.zeros(CHANNELS + 1))

    center_rgb, error_rgbs, html = cp.preview_palette(color, settings)
    assert error_rgbs is None
    x, y = _ring_sample(0)
    np.testing.assert_array_equal(
        pixels[y, x], (*center_rgb, cp.MAX_CHANNEL_VALUE),
    )

    plain = cp.build_color_preview(center_rgb, None)
    titled = cp.build_color_preview(
        center_rgb, None, name, note, html=html,
    )
    changed = _rgb_changed(titled, plain)
    top_columns = np.flatnonzero(changed[:SIZE // 2].any(axis=0))
    assert top_columns.size
    top_width = top_columns.max() - top_columns.min() + 1
    assert 2. * cp.INNER_RADIUS < top_width <= SIZE

    # The name, note, and HTML lines form three separate vertical bands.
    rows = np.flatnonzero(changed.any(axis=1))
    groups = np.split(rows, np.flatnonzero(np.diff(rows) > 1) + 1)
    assert len(groups) == 3
    assert groups[2][0] > cp.CENTER
