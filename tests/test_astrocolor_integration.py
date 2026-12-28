"""End-to-end checks of the AstroColor/TCT boundary."""

from io import BytesIO
from pathlib import Path

import astrocolor as ac
import numpy as np
from PIL import Image

import truecolortools.image_processing as ip
import truecolortools.plotter as pl
from truecolortools import core, gui
from truecolortools.main import compose_plot_data


def test_spectral_objects_are_hashable():
    spectrum = ac.get_standard_spectrum('Sun')
    photometry = ac.Photospectrum(ac.FilterSet.get('Generic/Bessell.V'), [1.])
    assert hash(spectrum) == hash(ac.get_standard_spectrum('Sun'))
    assert hash(photometry) == hash(ac.Photospectrum(ac.FilterSet.get('Generic/Bessell.V'), [1.]))
    pinned = {spectrum: '#ffffff', photometry: '#000000'}
    assert spectrum in pinned
    assert photometry in pinned


def test_photometry_uses_astrocolor():
    v_filter = core.get_filter('Generic/Bessell.V')
    value, _ = ac.get_photometry(ac.get_standard_spectrum('Sun'), v_filter)
    assert value > 0
    np.testing.assert_allclose(
        value,
        ac.get_photometry(ac.get_standard_spectrum('Sun') * 2, v_filter)[0] / 2,
    )


def test_spectrometry_of_flat_spectrum():
    wavelength_nm = np.arange(500, 701, 5)
    spectrum = ac.Spectrum(wavelength_nm, np.ones_like(wavelength_nm))
    reconstructed = ac.get_spectrometry(spectrum, ac.visible_range, clip=True)
    assert reconstructed.wavelength_nm[0] == ac.visible_range[0]
    assert reconstructed.wavelength_nm[-1] == ac.visible_range[-1]
    np.testing.assert_allclose(reconstructed.spectral_dist, 1.0)


def test_color_pipeline():
    color = ac.ColorPoint.from_spectral_data(ac.get_standard_spectrum('Sun', 'CALSPEC'))
    srgb = ac.ColorSystem('sRGB', 'Illuminant E')
    converted = color.to_color_system(srgb)
    settings = ac.DisplaySettings(
        color_system=srgb,
        gamma_correction=True,
        maximize_brightness=True,
    )
    rendered, _ = converted.render(settings)
    assert rendered.shape == (3,)
    assert np.all(rendered >= 0)
    assert np.all(rendered <= 1)
    assert converted.to_html(settings).startswith('#')


def test_color_image_png_bytes():
    image = ac.ColorImage(np.ones((3, 4, 5)), color_system=ac.xyz_color_system)
    settings = ac.DisplaySettings(
        color_system=ac.xyz_color_system,
        gamma_correction=False,
        maximize_brightness=False,
    )
    data = ip.color_image_to_bytes(image, settings)
    assert data.startswith(b'\x89PNG\r\n\x1a\n')


def test_color_image_png_bytes_preserves_orientation():
    values = np.zeros((3, 4, 5))
    values[:, 1, 3] = [1.0, 0.5, 0.25]
    image = ac.ColorImage(values, color_system=ac.xyz_color_system)
    settings = ac.DisplaySettings(
        color_system=ac.xyz_color_system,
        gamma_correction=False,
        maximize_brightness=False,
    )
    decoded = Image.open(BytesIO(ip.color_image_to_bytes(image, settings)))
    assert decoded.size == (image.width, image.height)
    assert decoded.getpixel((1, 3)) == (255, 128, 64)


def test_plot_spectra(tmp_path: Path):
    spectrum = ac.get_standard_spectrum('Sun', 'CALSPEC')
    fig = pl.plot_spectra(
        {spectrum: '#ffffff'}, False, False, False, 'en', (3, 2), 70
    )
    path = tmp_path / 'spectra.png'
    fig.savefig(path)
    assert path.stat().st_size > 0
    pl.close_figure(fig)


def test_plot_filters():
    filters = [core.get_filter('Generic/Bessell.V'), core.get_filter('Generic/Bessell.B')]
    fig = pl.plot_filters(
        filters,
        ac.ColorSystem('sRGB', 'Illuminant E'),
        'en',
        (3, 2),
        70,
    )
    assert len(fig.axes) == 1
    pl.close_figure(fig)


def test_blackbody_is_not_plotted_as_pinned_on_other_tab():
    database_spectrum = ac.get_standard_spectrum('Sun', 'CALSPEC')
    blackbody = core.blackbody_spectrum(ac.visible_range, 3000)
    tab1_item = (database_spectrum, '#111111')
    tab3_item = (blackbody, '#222222')

    on_tab1 = compose_plot_data({}, True, 'tab1', tab1_item, tab3_item)
    assert database_spectrum in on_tab1
    assert blackbody not in on_tab1

    on_tab3 = compose_plot_data({}, True, 'tab3', tab1_item, tab3_item)
    assert blackbody in on_tab3
    assert database_spectrum not in on_tab3

    cleared = compose_plot_data({}, False, 'tab3', tab1_item, tab3_item)
    assert cleared == {}

    pinned = compose_plot_data({blackbody: '#222222'}, False, 'tab1', tab1_item, tab3_item)
    assert pinned == {blackbody: '#222222'}


def _layout_keys(layout: object) -> list[object]:
    """Collects element keys from a FreeSimpleGUI layout, including containers."""
    keys: list[object] = []

    def walk(item: object) -> None:
        if isinstance(item, (list, tuple)):
            for child in item:
                walk(child)
            return
        key = getattr(item, 'Key', None)
        if key is not None:
            keys.append(key)
        rows = getattr(item, 'Rows', None)
        if rows is not None:
            walk(rows)

    walk(layout)
    return keys


def test_gui_layout_smoke():
    layout = gui.generate_layout(
        preview_size=(256, 256),
        filters_plot_size=(500, 200),
        img_preview_size=(256, 128),
        facilities=('Generic',),
        tab3_overexposure_limit=3e5,
        color_space='sRGB',
        white_point='Illuminant E',
        gamma=True,
        brMax=False,
        brGeom=True,
        tab2_num=8,
        lang='en',
        tab1_filter_id='Generic/Bessell.V',
        tab3_filter_id='Generic/Bessell.V',
    )
    assert isinstance(layout, list)
    assert layout
    tab_group = layout[1][1]
    assert [tab.Key for tab in tab_group.Rows[0]] == ['tab1', 'tab2', 'tab3', 'tab4']

    keys = _layout_keys(layout)
    assert len(keys) == len(set(keys))
    assert 'tab1_preview' in keys
    assert 'tab1_html' not in keys
    assert 'tab1_title2' not in keys
    assert {'tab1_copy_html', 'tab1_format_output'} <= set(keys)
    assert '-ShowUncertainty-' in keys
    assert {'tab1_r', 'tab1_g', 'tab1_b', 'tab1_in_filter', 'tab1_convolved'}.isdisjoint(keys)
    assert {'tab3_r', 'tab3_g', 'tab3_b'}.isdisjoint(keys)
    assert 'tab1_apply_filter' not in keys
    assert 'tab3_preview' in keys
    assert 'tab3_html' not in keys
    assert 'tab3_title2' not in keys
    assert {'tab3_radiance_text', 'tab3_radiance', 'tab3_dimension1'} <= set(keys)
    assert 'tab3_in_filter' in keys
    assert 'tab3_apply_filter' not in keys
    assert {'tab3_copy_html', 'tab3_format_output'} <= set(keys)
    assert 'tab3_convolved' not in keys
    # Color details and output settings live in their own window.
    assert '-bitDepth-' not in keys
    assert '-rounding-' not in keys
    assert 'tab2_apply_filters' not in keys
    assert {'tab2_slope_bounds_text', 'tab2_slope_min', 'tab2_slope_max'} <= set(keys)


def test_color_details_layout_smoke():
    keys = set(_layout_keys(gui.generate_color_details_layout('en', 1, 3)))
    assert {
        'W2_bitDepth', 'W2_rounding', 'W2_html', 'W2_rgb', 'W2_swatch', 'W2_close',
        'W2_heading', 'W2_r', 'W2_g', 'W2_b', 'W2_filter', 'W2_convolved',
    } <= keys
    assert 'W2_title' not in keys
