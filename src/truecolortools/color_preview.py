"""
Renders circular color previews with 3-sigma error sectors for the GUI.

The preview is a disk with the object's color and, optionally, six ring sectors
colored with `ColorPoint.error_colors(sigma=ERROR_SIGMA)`. The central disk
shows the object name, optional note, and HTML color from `ColorPoint.to_html()`.
Name and note are opaque; HTML and sector labels are translucent. Geometry masks
and fonts are cached, and the result is returned as PNG bytes for the GUI.
"""

from collections.abc import Sequence
from dataclasses import replace
from functools import lru_cache
from io import BytesIO
from math import pi, sqrt

import astrocolor as ac
import numpy as np
import numpy.typing as npt
from PIL import Image, ImageDraw, ImageFont

import truecolortools.auxiliary as aux
from truecolortools.font_loader import get_style_font, needs_fallback

PREVIEW_SIZE = 256  # pixels, even
INNER_RADIUS_RATIO = 0.64
SUPERSAMPLING = 4  # samples per axis, PREVIEW_SIZE * SUPERSAMPLING must be even
ERROR_SIGMA = 3.
SECTOR_COUNT = 6
SECTOR_ANGLE = 2. * pi / SECTOR_COUNT
CHANNEL_COUNT = 3
MAX_CHANNEL_VALUE = 255

CENTER = (PREVIEW_SIZE - 1) / 2.
OUTER_RADIUS = PREVIEW_SIZE / 2.
INNER_RADIUS = OUTER_RADIUS * INNER_RADIUS_RATIO
LABEL_RADIUS = (OUTER_RADIUS + INNER_RADIUS) / 2.
SQRT3 = sqrt(3.)

# Ring sector index -> index in `ColorPoint.error_colors()` (`+σ1, -σ1, +σ2,
# -σ2, +σ3, -σ3`). Opposite sectors show opposite ends of the same axis.
SECTOR_ERROR_ORDER = (0, 2, 4, 1, 3, 5)
_SIGMA_LABEL = f'{ERROR_SIGMA:g}'
SECTOR_LABELS = (
    f'+{_SIGMA_LABEL}σ₁',
    f'+{_SIGMA_LABEL}σ₂',
    f'+{_SIGMA_LABEL}σ₃',
    f'−{_SIGMA_LABEL}σ₁',
    f'−{_SIGMA_LABEL}σ₂',
    f'−{_SIGMA_LABEL}σ₃',
)
SECTOR_LABEL_POSITIONS = tuple(
    (
        CENTER + LABEL_RADIUS * np.sin((index + 0.5) * SECTOR_ANGLE),
        CENTER - LABEL_RADIUS * np.cos((index + 0.5) * SECTOR_ANGLE),
    )
    for index in range(SECTOR_COUNT)
)

FONT_SIZE = 19  # px, HTML color and sigma labels
NAME_FONT_SIZE = 22  # px, object name and note
LINE_GAP = 3.8  # px
HTML_TEXT_ALPHA = 0.5
SIGMA_TEXT_ALPHA = 0.25


def _render_rgb(
    color: ac.ColorPoint, settings: ac.DisplaySettings,
) -> npt.NDArray[np.uint8]:
    values, _ = color.render(settings)
    return aux.to_rgb_uint8(values)


def preview_palette(
    color: ac.ColorPoint, settings: ac.DisplaySettings, *,
    show_errors: bool = True,
) -> tuple[npt.NDArray[np.uint8], npt.NDArray[np.uint8] | None, str]:
    """
    Returns central RGB, optional six error RGBs, and the HTML color.

    Error RGBs follow `ColorPoint.error_colors()` order at `ERROR_SIGMA` and
    share one display scale with the central color, so sectors show the
    uncertainty size.
    """
    working = (
        color if color.color_system == settings.color_system
        else color.to_color_system(settings.color_system)
    )
    center_rgb = _render_rgb(working, settings)
    html = working.to_html(settings)
    if not show_errors:
        return center_rgb, None, html
    error_colors = working.error_colors(sigma=ERROR_SIGMA)
    if error_colors is None:
        return center_rgb, None, html
    error_settings = settings
    if settings.maximize_brightness:
        # Sectors share the central color's brightness normalization, otherwise
        # each error endpoint would be normalized independently.
        maximum = float(working.spectral_dist.max())
        if not np.isfinite(maximum) or maximum < 0:
            return center_rgb, None, html
        scale_factor = (
            settings.scale_factor / maximum if maximum > 0
            else settings.scale_factor
        )
        error_settings = replace(
            settings,
            maximize_brightness=False,
            scale_factor=scale_factor,
        )
    error_rgbs = np.stack([
        _render_rgb(error_color, error_settings)
        for error_color in error_colors
    ])
    return center_rgb, error_rgbs, html


@lru_cache(maxsize=1)
def _coverage() -> tuple[
    npt.NDArray[np.float32], npt.NDArray[np.float32],
]:
    """
    Returns coverage masks for the disk and six sectors, plus total alpha.

    Masks have shape `(SECTOR_COUNT + 1, size, size)`.
    """
    size = PREVIEW_SIZE
    supersampling = SUPERSAMPLING
    high_size = size * supersampling

    # Supersampled sample offsets from the image center. An even high_size
    # keeps every sample off the coordinate axes, so the quadrants split
    # cleanly into negative and positive halves.
    offset = (
        np.arange(high_size, dtype=np.float64) - (high_size - 1) / 2
    ) / supersampling
    split = high_size // 2
    top_rows = left_cols = slice(0, split)
    bottom_rows = right_cols = slice(split, high_size)

    abs_offset = np.abs(offset)
    abs_dx = abs_offset[np.newaxis, :]
    abs_dy = abs_offset[:, np.newaxis]
    labels = np.empty((high_size, high_size), dtype=np.uint8)

    # 0 is outside, 1 is the inner disk, and 2..7 are the ring sectors
    # clockwise from the upper-right one.
    # Perf: fill the four quadrants with linear wedge tests instead of a
    # nested np.where over the whole grid. Cold geometry masks measured
    # ~39 -> ~21 ms.
    top_limit = SQRT3 * abs_dy[top_rows]
    bottom_limit = SQRT3 * abs_dy[bottom_rows]
    labels[top_rows, right_cols] = np.where(
        abs_dx[:, right_cols] < top_limit, 2, 3
    )
    labels[top_rows, left_cols] = np.where(
        abs_dx[:, left_cols] > top_limit, 6, 7
    )
    labels[bottom_rows, right_cols] = np.where(
        abs_dx[:, right_cols] > bottom_limit, 3, 4
    )
    labels[bottom_rows, left_cols] = np.where(
        abs_dx[:, left_cols] < bottom_limit, 5, 6
    )

    offset_sq = offset * offset
    radius_sq = offset_sq[:, np.newaxis] + offset_sq[np.newaxis, :]
    labels[radius_sq > OUTER_RADIUS ** 2] = 0
    labels[radius_sq <= INNER_RADIUS ** 2] = 1

    category_count = SECTOR_COUNT + 2
    sample_count = supersampling ** 2
    pixel_count = size ** 2
    blocks = labels.reshape(size, supersampling, size, supersampling)
    cells = np.arange(pixel_count, dtype=np.intp)[:, np.newaxis]
    ids = (
        cells * category_count
        + blocks.transpose(0, 2, 1, 3).reshape(pixel_count, -1)
    )
    counts = np.bincount(
        ids.ravel(), minlength=pixel_count * category_count
    ).reshape(size, size, category_count)
    masks = counts[:, :, 1:].astype(np.float32)
    masks *= np.float32(1. / sample_count)
    masks = np.ascontiguousarray(masks.transpose(2, 0, 1))
    alpha = np.ascontiguousarray(masks.sum(axis=0))
    masks.setflags(write=False)
    alpha.setflags(write=False)
    return masks, alpha


def _fit_name_font(
    texts: Sequence[str], max_width: float,
) -> ImageFont.FreeTypeFont:
    """ Fits text using Condensed-Bold before shrinking it. """
    fallback = needs_fallback(*texts)
    regular = get_style_font(
        'normal_bold', NAME_FONT_SIZE, fallback=fallback,
    )
    width = max((regular.getlength(text) for text in texts), default=0.)
    if width <= max_width:
        return regular
    condensed = get_style_font(
        'condensed_bold', NAME_FONT_SIZE, fallback=fallback,
    )
    width = max((condensed.getlength(text) for text in texts), default=0.)
    if width <= max_width:
        return condensed
    shrunken_size = max(1, int(NAME_FONT_SIZE * max_width / width))
    return get_style_font(
        'condensed_bold', shrunken_size, fallback=fallback,
    )


def _draw_text_overlay(
    rgba: npt.NDArray[np.uint8], center_rgb: npt.NDArray[np.float64],
    name: str, note: str, html: str, labels: bool, has_errors: bool,
) -> npt.NDArray[np.uint8]:
    """ Draws the central name/note/HTML block and optional sector labels. """
    shade = (
        MAX_CHANNEL_VALUE
        if aux.use_white_text(center_rgb / MAX_CHANNEL_VALUE)
        else 0
    )
    opaque = (shade, shade, shade, MAX_CHANNEL_VALUE)
    html_fill = (
        shade, shade, shade, round(HTML_TEXT_ALPHA * MAX_CHANNEL_VALUE),
    )
    sigma_fill = (
        shade, shade, shade, round(SIGMA_TEXT_ALPHA * MAX_CHANNEL_VALUE),
    )

    image = Image.fromarray(rgba)
    overlay = Image.new('RGBA', image.size, (0, 0, 0, 0))
    draw = ImageDraw.Draw(overlay)
    small_font = get_style_font('normal_bold', FONT_SIZE)
    if name or note:
        name_line = f'{name}:' if name and note else name
        max_width = 2. * INNER_RADIUS if has_errors else PREVIEW_SIZE
        name_font = _fit_name_font(
            [text for text in (name_line, note) if text], max_width,
        )
        if note:
            note_bbox = name_font.getbbox(note, anchor='mm')
            name_y = CENTER + note_bbox[1] - LINE_GAP
            html_top = CENTER + note_bbox[3] + LINE_GAP
        else:
            name_y = CENTER - LINE_GAP / 2.
            html_top = CENTER + LINE_GAP / 2.
        if name:
            draw.text(
                (CENTER, name_y), name_line,
                fill=opaque, font=name_font, anchor='mb',
            )
        if note:
            draw.text(
                (CENTER, CENTER), note,
                fill=opaque, font=name_font, anchor='mm',
            )
        if html:
            draw.text(
                (CENTER, html_top), html,
                fill=html_fill, font=small_font, anchor='mt',
            )
    if labels and has_errors:
        for position, text in zip(SECTOR_LABEL_POSITIONS, SECTOR_LABELS):
            draw.text(
                position, text, fill=sigma_fill, font=small_font, anchor='mm',
            )
    return np.array(Image.alpha_composite(image, overlay), dtype=np.uint8)


def build_color_preview(
    center_rgb: npt.ArrayLike, error_rgbs: npt.ArrayLike | None,
    name: str = '', note: str = '', *,
    html: str = '',
    labels: bool = True,
) -> npt.NDArray[np.uint8]:
    """
    Builds an RGBA preview image with NumPy supersampled masks.

    `error_rgbs` is six RGB colors in `ColorPoint.error_colors()` order or
    `None` for a full disk. Name/note/HTML are drawn in the central disk.
    """
    center = np.asarray(center_rgb, dtype=np.float64)
    masks, alpha = _coverage()
    if error_rgbs is None:
        has_errors = False
        center_u8 = np.round(
            np.clip(center, 0., float(MAX_CHANNEL_VALUE))
        ).astype(np.uint8)
        rgb = np.zeros((*alpha.shape, CHANNEL_COUNT), dtype=np.uint8)
        rgb[alpha > 0.] = center_u8
    else:
        has_errors = True
        errors = np.asarray(error_rgbs, dtype=np.float64)
        palette = np.vstack((
            center[np.newaxis, :], errors[list(SECTOR_ERROR_ORDER)],
        )).astype(np.float32)
        premultiplied = np.tensordot(palette, masks, axes=(0, 0))
        safe_alpha = np.where(alpha > 0., alpha, 1.)
        rgb = np.moveaxis(premultiplied, 0, -1) / safe_alpha[..., np.newaxis]
        rgb = np.round(
            np.clip(rgb, 0., float(MAX_CHANNEL_VALUE))
        ).astype(np.uint8)
    alpha_u8 = np.round(
        np.clip(alpha, 0., 1.) * MAX_CHANNEL_VALUE
    ).astype(np.uint8)
    rgba = np.concatenate((rgb, alpha_u8[..., np.newaxis]), axis=2)
    if name or note or (has_errors and labels):
        rgba = _draw_text_overlay(
            rgba, center, name, note, html, labels, has_errors,
        )
    return rgba


def encode_preview_png(rgba: npt.NDArray[np.uint8]) -> bytes:
    """ Encodes an RGBA preview array as PNG bytes for the GUI. """
    buffer = BytesIO()
    Image.fromarray(rgba).save(buffer, format='PNG')
    return buffer.getvalue()


def render_color_preview(
    color: ac.ColorPoint, settings: ac.DisplaySettings,
    name: str = '', note: str = '', *,
    labels: bool = True,
    show_uncertainty: bool = True,
) -> bytes:
    """ Renders a preview with the NumPy rasterizer and returns PNG bytes. """
    center_rgb, error_rgbs, html = preview_palette(
        color, settings, show_errors=show_uncertainty,
    )
    rgba = build_color_preview(
        center_rgb, error_rgbs, name, note, html=html, labels=labels,
    )
    return encode_preview_png(rgba)
