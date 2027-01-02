""" Generates and launches a graphical interface that accesses other modules. """

# FreeSimpleGUI returns `Element | None` and types `update(*args)` loosely.
# The event loop is dynamic by design; suppress only GUI-related diagnostics.
# pyright: reportArgumentType=false, reportAttributeAccessIssue=false, reportOptionalSubscript=false, reportOptionalMemberAccess=false, reportPossiblyUnboundVariable=false

from collections.abc import Mapping
from functools import partial
from pathlib import Path
from threading import Thread
from time import strftime

import astrocolor as ac
import FreeSimpleGUI as sg
import numpy as np
from astrocolor.errors import FilterNotFoundError

import truecolortools.auxiliary as aux
import truecolortools.color_preview as cp
import truecolortools.database as db
import truecolortools.filter_catalog as fc
import truecolortools.image_processing as ip
import truecolortools.plotter as pl
import truecolortools.strings as tr
from truecolortools import gui
from truecolortools.core import (
    DatabaseEntry,
    blackbody_spectrum,
    get_filter,
    sun_norm,
)
from truecolortools.database import ObjectName
from truecolortools.table_generator import generate_table

PACKAGE_DIR = Path(__file__).parent

type PlotItem = tuple[ac.Spectrum | ac.Photospectrum, str]
type PlotData = dict[ac.Spectrum | ac.Photospectrum, str]


def _current_plot_item(obj_name: object, spectrum: ac.Spectrum | ac.Photospectrum | None, html: str | None) -> PlotItem | None:
    """ Returns a plot item only when the current tab has a complete spectrum. """
    if obj_name and spectrum is not None and html is not None:
        return spectrum, html
    return None


def compose_plot_data(
    pinned: Mapping[ac.Spectrum | ac.Photospectrum, str],
    plot_current: bool,
    current_tab: str,
    tab1_item: PlotItem | None,
    tab3_item: PlotItem | None,
) -> PlotData:
    """
    Builds the plot contents from pinned spectra and the current tab only.

    A spectrum from another tab is never added: it is a transient preview, not
    a pinned object, and must disappear when the user switches tabs.
    """
    data = dict(pinned)
    if not plot_current:
        return data
    if current_tab == 'tab1':
        current_item = tab1_item
    elif current_tab == 'tab3':
        current_item = tab3_item
    else:
        current_item = None
    if current_item is not None:
        data[current_item[0]] = current_item[1]
    return data


def _safe_scale_factor(value: object) -> float:
    """ Returns a non-negative scale factor, falling back to 1 on invalid input. """
    try:
        factor = float(value)  # pyright: ignore[reportArgumentType]
    except (TypeError, ValueError):
        return 1.
    return max(0., factor) if np.isfinite(factor) else 1.


def _black_color_point() -> ac.ColorPoint:
    """ Returns the black display color shown for a failed database object. """
    return ac.ColorPoint([0., 0., 0.])


def launch_window(lang: str):

    # Databases declaration
    database_folders = ('spectra', 'spectra_extras')
    objectsDB, refsDB = {}, {}
    namesDB = {}
    tagsDB = []
    # Local profiles are available immediately; the SVO FPS catalog is merged
    # in the background so that an unavailable server cannot block the GUI.
    tab4_catalog = fc.build_local_catalog()
    tab4_facilities = tuple(tab4_catalog)
    filter_ids = fc.catalog_filter_ids(tab4_catalog)
    filter_id_set = frozenset(filter_ids)

    def rebuild_filter_index() -> None:
        """ Refreshes the in-memory filter-ID index after catalog updates. """
        nonlocal filter_ids, filter_id_set
        filter_ids = fc.catalog_filter_ids(tab4_catalog)
        filter_id_set = frozenset(filter_ids)

    def is_complete_filter_id(value: str) -> bool:
        """ Whether `value` is a known filter ID or a numeric TCT filter. """
        return bool(value) and (value in filter_id_set or fc.is_numeric_filter_id(value))

    # Processing configuration
    default_tag = 'featured'
    default_color_space = 'sRGB'
    default_white_point = 'Illuminant E'
    color_system = ac.ColorSystem(default_color_space, default_white_point)
    default_gamma_correction = True
    brMax = False # albedo/chromaticity mode switcher
    brGeom = True # default albedo type (True==geometrical, False==spherical)
    bit_depth = 1
    rounding = 3
    tab3_overexposure_limit = 3e5 # W/m²

    # GUI configuration
    tab1_filter_id = 'Generic/Bessell.V'
    tab3_filter_id = 'Generic/Bessell.V'
    tab2_num = 8 # max number of image bands
    tab2_vis = 3 # current number of visible image bands
    tab2_mode = 1 # default mode of the Tab 2 input data
    preview_size = (cp.PREVIEW_SIZE, cp.PREVIEW_SIZE)
    img_preview_size = (256, 128)
    img_preview_area = img_preview_size[0] * img_preview_size[1]
    window0_size = (1120, 700)

    # Plots configuration
    spectra_dpi = 100
    spectra_plot_size = (1000, 500)
    spectra_figsize = (spectra_plot_size[0] / spectra_dpi, spectra_plot_size[1] / spectra_dpi)
    filters_dpi = 90
    filters_plot_size = (500, 200)
    filters_figsize = (filters_plot_size[0] / filters_dpi, filters_plot_size[1] / filters_dpi)
    tab4_filters_plot_size = (filters_plot_size[0] // 2, filters_plot_size[1])
    tab4_filters_figsize = (tab4_filters_plot_size[0] / filters_dpi, tab4_filters_plot_size[1] / filters_dpi)

    # Loading the icon
    with open(PACKAGE_DIR / 'window' / 'icon', 'rb') as file:
        icon = file.read()

    # Loading the window 0 title (program name + version)
    with open(PACKAGE_DIR / 'window' / 'title.txt', 'rb') as file:
        window0_title = file.readline().decode().strip()

    # Launching the main window
    sg.theme('MaterialDark')
    window0 = sg.Window(
        title=window0_title, size=window0_size, icon=icon, finalize=True, resizable=True, margins=(0, 0),
        layout=gui.generate_layout(
            preview_size=preview_size,
            filters_plot_size=filters_plot_size,
            img_preview_size=img_preview_size,
            tab3_overexposure_limit=tab3_overexposure_limit,
            color_space=default_color_space,
            white_point=default_white_point,
            gamma=default_gamma_correction,
            brMax=brMax,
            brGeom=brGeom,
            tab2_num=tab2_num,
            lang=lang,
            tab1_filter_id=tab1_filter_id,
            tab3_filter_id=tab3_filter_id,
            facilities=tab4_facilities,
        )
    )
    # Creating the plot and color-details window stubs
    window1 = None
    window2 = None
    format_source: str | None = None
    color_output_state: dict[str, tuple[ac.ColorPoint, ac.DisplaySettings]] = {}
    color_output_names: dict[str, ObjectName | None] = {}
    tab1_tab3_fig = tab1_tab3_fig_canvas_agg = None
    tab2_fig = tab2_fig_canvas_agg = None
    tab4_fig = tab4_fig_canvas_agg = None
    tab4_plotted_filter_id: str | None = None

    # Connection to the parallel thread of image processing
    tab2_logger = gui.create_logger(window0, 'tab2_thread')

    # A scrollable Column keeps its content at the requested width. Let the
    # Image processing band frames follow the canvas width instead, so their
    # fields stretch across the whole column.
    tab2_frames_column = window0['tab2_frames']
    def resize_tab2_frames(event) -> None:
        tab2_frames_column.TKColFrame.canvas.itemconfigure(
            tab2_frames_column.TKColFrame.frame_id, width=event.width
        )
    _ = tab2_frames_column.TKColFrame.canvas.bind('<Configure>', resize_tab2_frames)

    pending_catalog_requests: set[tuple[str, str, str]] = set()

    def request_catalog(kind: str, facility: str = '', instrument: str = '') -> None:
        """ Refreshes one catalog level without blocking the GUI thread. """
        request = (kind, facility, instrument)
        if request in pending_catalog_requests:
            return
        pending_catalog_requests.add(request)

        def worker() -> None:
            try:
                match kind:
                    case 'facilities':
                        payload = tuple(ac.get_facilities())
                    case 'instruments':
                        payload = (facility, tuple(ac.get_instruments(facility)))
                    case 'bands':
                        payload = (facility, instrument, tuple(ac.get_bands(facility, instrument)))
                    case _:
                        return
                window0.write_event_value(('tab4_catalog', kind), payload)
            except Exception:  # noqa: BLE001
                # Worker boundary: any failure must keep the local catalog
                # and let `finally` clear the pending request.
                return
            finally:
                pending_catalog_requests.discard(request)
        Thread(target=worker, daemon=True).start()

    def update_svo_status() -> None:
        """ Shows whether SVO FPS was reachable during the last 24 hours. """
        online = fc.server_is_recently_reachable()
        window0['tab4_status'].update(
            tr.gui_up_to_date[lang] if online else tr.gui_offline[lang],
            text_color=gui.text_color if online else '#FF6B6B',
        )

    # Start with the local catalog, then merge the server catalog when it answers.
    update_svo_status()
    request_catalog('facilities')

    # Setting default color previews
    blank_preview = cp.encode_preview_png(
        cp.build_color_preview([0, 0, 0], None)
    )
    for prefix in ('tab1', 'tab3'):
        window0[f'{prefix}_preview'].update(data=blank_preview)

    # Setting plots templates
    limit_to_vis = False
    normalize_at_550nm = False
    light_theme = False
    # AstroColor hashes spectral content; never mutate a pinned spectrum.
    pinned_spectra_and_colors: dict[ac.Spectrum | ac.Photospectrum, str] = {} # for tabs 1 and 3
    plot_current = True # show the current tab's spectrum in addition to pinned ones
    mean_spectrum = [] # for tab 2

    # Default values to avoid errors
    tab1_obj_name = tab1_html = tab1_spectrum = None
    tab1_body: DatabaseEntry | None = None
    tab1_albedo_note = tr.gui_blank_note
    tab2_preview = None
    tab2_filters = []
    tab2_filters_checklist = np.zeros(tab2_num, dtype='bool')
    tab2_filters_were_updated = False
    tab3_obj_name = tab3_html = tab3_spectrum = None
    tab4_facility = tab4_instrument = tab4_band = ''
    tab4_filter_id = ''

    def parse_tab2_filters(values) -> tuple[list[ac.Filter], np.ndarray]:
        """ Reads the Filter ID / nm fields of the visible image bands. """
        filters: list[ac.Filter] = []
        checklist = np.zeros(tab2_num, dtype='bool')
        for i in range(tab2_vis):
            raw_filter = values[f'tab2_filter{i}']
            filter_id = raw_filter.strip() if isinstance(raw_filter, str) else ''
            if not filter_id or not is_complete_filter_id(filter_id):
                continue
            try:
                filters.append(get_filter(filter_id))
            except (FilterNotFoundError, ValueError, OSError):
                continue
            checklist[i] = True
        return filters, checklist

    def run_image_parser(
        image_mode: int, preview_flag: bool, chunks: str, single_file: str,
        files: list, filters: list, formulas: list,
        sun_divide: bool, sun_multiply: bool, photons: bool, upscale: bool,
        slope_min: str, slope_max: str,
    ) -> None:
        """
        Runs the image parser with the inputs frozen when the thread starts.

        The event loop reassigns its local variables on every event, so the
        caller captures them first and passes them here as plain arguments.
        """
        extrapolation_slope_bounds = ip.parse_extrapolation_slope_bounds(slope_min, slope_max)
        ip.image_parser(
            image_mode=image_mode,
            preview_flag=preview_flag,
            px_lower_limit=img_preview_area,
            px_upper_limit=int(float(chunks) * 1e6), # megapixels to pixels
            single_file=single_file,
            files=files,
            filters=filters,
            formulas=formulas,
            sun_divide=sun_divide,
            sun_multiply=sun_multiply,
            photons=photons,
            upscale=upscale,
            log=tab2_logger,
            extrapolation_slope_bounds=extrapolation_slope_bounds,
        )

    def tab1_tab3_update_plot(fig, fig_canvas_agg, current_tab, limit_to_vis, normalize_at_550nm, light_theme: bool, lang: str):
        pl.close_figure(fig)
        fig_canvas_agg.get_tk_widget().forget()
        dict_to_plot = compose_plot_data(
            pinned_spectra_and_colors,
            plot_current,
            current_tab,
            _current_plot_item(tab1_obj_name, tab1_spectrum, tab1_html),
            _current_plot_item(tab3_obj_name, tab3_spectrum, tab3_html),
        )
        fig = pl.plot_spectra(dict_to_plot, limit_to_vis, normalize_at_550nm, light_theme, lang, spectra_figsize, spectra_dpi)
        fig_canvas_agg = pl.draw_figure(window1['W1_canvas'].TKCanvas, fig)
        return fig, fig_canvas_agg

    def tab4_update_plot(lang: str, force: bool = False) -> None:
        """ Redraws the preview only when the selected filter actually changes. """
        nonlocal tab4_fig, tab4_fig_canvas_agg, tab4_plotted_filter_id
        target_filter_id = tab4_filter_id or None
        if not force and target_filter_id == tab4_plotted_filter_id and tab4_fig is not None:
            return
        if tab4_fig is not None:
            pl.close_figure(tab4_fig)
        if tab4_fig_canvas_agg is not None:
            tab4_fig_canvas_agg.get_tk_widget().forget()
        filters_to_plot: list[ac.Filter] = []
        if target_filter_id is not None:
            try:
                filters_to_plot.append(get_filter(target_filter_id))
            except (FilterNotFoundError, ValueError, OSError):
                pass
        tab4_fig = pl.plot_filters(filters_to_plot, color_system, lang, tab4_filters_figsize, filters_dpi)
        tab4_fig_canvas_agg = pl.draw_figure(window0['tab4_canvas'].TKCanvas, tab4_fig)
        tab4_plotted_filter_id = target_filter_id

    def tab2_update_plot() -> None:
        """ Redraws the image filter profiles on the embedded canvas. """
        nonlocal tab2_fig, tab2_fig_canvas_agg, tab2_filters_were_updated
        # The first opening shows only the color matching functions; later
        # redraws add the selected filters and the mean spectrum.
        filters_to_plot: list[ac.Filter] = []
        if tab2_fig is not None:
            pl.close_figure(tab2_fig)
            filters_to_plot = [*tab2_filters, *mean_spectrum]
        if tab2_fig_canvas_agg is not None:
            tab2_fig_canvas_agg.get_tk_widget().forget()
        tab2_fig = pl.plot_filters(filters_to_plot, color_system, lang, filters_figsize, filters_dpi)
        tab2_fig_canvas_agg = pl.draw_figure(window0['tab2_canvas'].TKCanvas, tab2_fig)
        tab2_filters_were_updated = False

    tab4_update_plot(lang, force=True)

    def update_channel_fields(prefix: str, color: ac.ColorPoint, settings: ac.DisplaySettings) -> None:
        """ Updates the R/G/B channel fields in the color details window. """
        if window2 is None or format_source != prefix:
            return
        rendered, uncertainty = color.render(settings)
        channels = np.clip(np.asarray(rendered, dtype=float), 0., 1.)
        standard_deviation = (
            None if uncertainty is None
            else np.asarray(uncertainty.standard_deviation, dtype=float)
        )
        for index, channel in enumerate(('r', 'g', 'b')):
            error = None if standard_deviation is None else float(standard_deviation[index])
            window2[f'W2_{channel}'].update(aux.format_measurement(float(channels[index]), error))

    def refresh_color_details() -> None:
        """ Shows the current object's color with the global output settings. """
        if window2 is None:
            return
        swatch = window2['W2_swatch']
        swatch.erase()
        obj_name = None if format_source is None else color_output_names.get(format_source)
        if obj_name is None:
            heading = ''
        else:
            name = obj_name.indexed_name(lang)
            note = obj_name.note(lang)
            heading = f'{name}: {note}' if name and note else (name or note)
        window2['W2_heading'].update(heading)
        wrap_width = window2['W2_note'].Widget.winfo_width()
        window2['W2_heading'].Widget.configure(
            wraplength=wrap_width if wrap_width > 50 else 300,
            justify='center',
        )
        state = None if format_source is None else color_output_state.get(format_source)
        if state is None:
            window2['W2_html'].update('')
            window2['W2_rgb'].update('')
            for channel in ('r', 'g', 'b'):
                window2[f'W2_{channel}'].update('')
            return
        color, settings = state
        html = color.to_html(settings)
        # Celestia SSC files use space-separated color components; omitting
        # brackets and commas lets the RGB line be pasted into an SSC directly.
        rgb = ' '.join(str(float(value)) for value in color.to_bit(bit_depth, settings=settings).round(rounding))
        window2['W2_html'].update(html)
        window2['W2_rgb'].update(rgb)
        swatch.draw_rectangle((0, 0), (220, 44), fill_color=html, line_color=html)
        update_channel_fields(format_source or '', color, settings)

    def update_color_details_source(source: str) -> None:
        """ Updates the details window's filter field and photometry for a tab. """
        if window2 is None:
            return
        if source == 'tab1':
            filter_id = tab1_filter_id
            spectrum = tab1_spectrum
        elif source == 'tab3':
            filter_id = tab3_filter_id
            spectrum = tab3_spectrum
        else:
            return
        window2['W2_filter'].update(filter_id)
        if filter_id and spectrum is not None:
            update_synthetic_measurement(source, spectrum, filter_id)
        else:
            window2['W2_convolved'].update('')
        refresh_color_details()

    def open_color_details(source: str) -> None:
        """ Opens the unified color details window for the selected tab or focuses it. """
        nonlocal window2, format_source
        format_source = source
        if window2 is None:
            window2 = sg.Window(
                tr.gui_color_details[lang],
                gui.generate_color_details_layout(lang, bit_depth, rounding),
                icon=icon, finalize=True, element_justification='center', modal=False,
            )
            window2.TKroot.update_idletasks()
        else:
            window2.bring_to_front()
        update_color_details_source(source)

    def update_preview(
        prefix: str,
        color: ac.ColorPoint,
        settings: ac.DisplaySettings,
        obj_name: ObjectName | None,
    ) -> None:
        """ Renders the color preview image with the current object name. """
        name = obj_name.indexed_name(lang) if obj_name is not None else ''
        note = obj_name.note(lang) if obj_name is not None else ''
        show_uncertainty = (
            bool(window0.ReturnValuesDictionary.get('-ShowUncertainty-', True))
            if prefix == 'tab1' else True
        )
        image = cp.render_color_preview(
            color, settings, name, note, show_uncertainty=show_uncertainty,
        )
        window0[f'{prefix}_preview'].update(data=image)

    def update_color_output(
        prefix: str,
        color: ac.ColorPoint,
        settings: ac.DisplaySettings,
        obj_name: ObjectName | None,
    ) -> str:
        """ Updates the preview image and R/G/B channel fields of a color preview. """
        html = color.to_html(settings)
        color_output_state[prefix] = (color, settings)
        color_output_names[prefix] = obj_name
        update_preview(prefix, color, settings, obj_name)
        if window2 is not None and format_source == prefix:
            refresh_color_details()
        return html

    def update_synthetic_measurement(prefix: str, spectrum: ac.Spectrum | ac.Photospectrum, filter_id: str) -> None:
        """ Updates the photometry field for the selected filter ID. """
        if window2 is None or format_source != prefix:
            return
        try:
            band = get_filter(filter_id)
            value, error = ac.get_photometry(spectrum, band)
        except (FilterNotFoundError, ValueError, OSError):
            window2['W2_convolved'].update('')
            return
        window2['W2_convolved'].update(aux.format_measurement(value, error))

    def update_tab3_radiance(spectrum: ac.Spectrum, filter_id: str) -> None:
        """ Restores the surface radiance in physical units for the selected filter. """
        try:
            value, _ = ac.get_photometry(spectrum, get_filter(filter_id))
        except (FilterNotFoundError, ValueError, OSError):
            window0['tab3_radiance'].update('—')
            return
        window0['tab3_radiance'].update(aux.exponential_notation(value))

    def validate_filter_id_input(key: str, value: object, target_window: sg.Window | None = None) -> str:
        """
        Accepts only filter IDs whose prefix exists in the local catalog.

        An invalid character is rejected by clearing the field, as requested.
        Numeric wavelengths remain valid because they are a local TCT extension.
        """
        text = str(value).strip()
        if not text:
            return ''
        if is_complete_filter_id(text) or fc.is_filter_id_prefix(text, filter_ids):
            return text
        (target_window if target_window is not None else window0)[key].update('')
        return ''

    # List of events that cause tab1_body / tab3_spectrum recalculation
    tab1_recalc_body_events = ('tab1_list', 'tab1_(re)load')
    tab3_recalc_spectrum_events = ('tab3_slider1', 'tab3_slider2', 'tab3_slider3')

    # List of events that cause color recalculation
    tab1_recalc_color_events = ('-AlbedoMode1-', '-AlbedoMode2-', '-SunMultiply0-', 'tab1_list', 'tab1_(re)load')
    tab3_recalc_color_events = ('tab3_slider1', 'tab3_slider2', 'tab3_slider3')

    # List of events that cause GUI output update
    tab1_update_gui_events = (
        '-ColorSpace-', '-ChromaticAdaptation-', '-GammaCorrection-', '-MaximizeBrightness-', '-ScaleFactor-',
        '-AlbedoMode1-', '-AlbedoMode2-', '-SunMultiply0-', '-ShowUncertainty-', 'tab1_list', 'tab1_(re)load'
    )
    tab2_update_gui_events = (
        '-ColorSpace-', '-ChromaticAdaptation-', '-GammaCorrection-', '-MaximizeBrightness-', '-ScaleFactor-', '-currentTab-',
    )
    tab3_update_gui_events = (
        '-ColorSpace-', '-ChromaticAdaptation-', '-GammaCorrection-', '-MaximizeBrightness-', '-ScaleFactor-',
        'tab3_slider1', 'tab3_slider2', 'tab3_slider3', 'tab3_overexposure_limit', 'tab3_slider4'
    )

    # GUI first loading flag
    tab1_loaded = False

    # Window events loop
    while True:
        window, event, values = sg.read_all_windows()

        # Closing one of the windows
        if event == sg.WIN_CLOSED or event == tr.gui_exit[lang]:
            window.close() # for pop-up windows, they're suddenly processed here too
            if window is window0:
                break # closing the main window = exit program
            elif window is window1:
                window1 = None # marking the plot window as closed
            elif window is window2:
                window2 = None # marking the color details window as closed

        # Events with the color details window
        elif window is window2:
            if event == 'W2_close':
                window2.close()
                window2 = None
            elif event == 'W2_bitDepth':
                try:
                    bit_depth = int(values['W2_bitDepth'])
                except (TypeError, ValueError):
                    pass
                else:
                    refresh_color_details()
            elif event == 'W2_rounding':
                try:
                    rounding = int(values['W2_rounding'])
                except (TypeError, ValueError):
                    pass
                else:
                    refresh_color_details()
            elif event == 'W2_filter':
                text = validate_filter_id_input('W2_filter', values['W2_filter'], window2)
                if format_source == 'tab1':
                    tab1_filter_id = text if is_complete_filter_id(text) else ''
                    if tab1_filter_id and tab1_spectrum is not None:
                        update_synthetic_measurement('tab1', tab1_spectrum, tab1_filter_id)
                    else:
                        window2['W2_convolved'].update('')
                elif format_source == 'tab3':
                    tab3_filter_id = text if is_complete_filter_id(text) else ''
                    window0['tab3_in_filter'].update(text)
                    if tab3_filter_id and tab3_spectrum is not None:
                        update_tab3_radiance(tab3_spectrum, tab3_filter_id)
                        update_synthetic_measurement('tab3', tab3_spectrum, tab3_filter_id)
                    else:
                        window0['tab3_radiance'].update('—')
                        window2['W2_convolved'].update('')

        # Opening the color details window from either color tab
        elif event == 'tab1_format_output':
            open_color_details('tab1')
        elif event == 'tab3_format_output':
            open_color_details('tab3')

        # Events with the plot window
        elif isinstance(event, str) and event.endswith('plot'):
            plot_current = True
            if not window1:
                window1 = sg.Window(
                    tr.plot_window_title[lang], gui.generate_plot_layout(lang, spectra_plot_size, limit_to_vis, normalize_at_550nm, light_theme), icon=icon,
                    finalize=True, element_justification='center'
                )
            else:
                pl.close_figure(tab1_tab3_fig)
                tab1_tab3_fig_canvas_agg.get_tk_widget().forget()
            dict_to_plot = compose_plot_data(
                pinned_spectra_and_colors,
                plot_current,
                window0.ReturnValuesDictionary['-currentTab-'],
                _current_plot_item(tab1_obj_name, tab1_spectrum, tab1_html),
                _current_plot_item(tab3_obj_name, tab3_spectrum, tab3_html),
            )
            tab1_tab3_fig = pl.plot_spectra(dict_to_plot, limit_to_vis, normalize_at_550nm, light_theme, lang, spectra_figsize, spectra_dpi)
            tab1_tab3_fig_canvas_agg = pl.draw_figure(window1['W1_canvas'].TKCanvas, tab1_tab3_fig)
        elif event == 'W1_path':
            tab1_tab3_fig.savefig(values['W1_path'], dpi=133.4) # 1200x800
        elif event in ('W1_limit_to_vis', 'W1_normalize', 'W1_light_theme'):
            limit_to_vis = values['W1_limit_to_vis']
            normalize_at_550nm = values['W1_normalize']
            light_theme = values['W1_light_theme']
            tab1_tab3_fig, tab1_tab3_fig_canvas_agg = tab1_tab3_update_plot(
                tab1_tab3_fig, tab1_tab3_fig_canvas_agg,
                window0.ReturnValuesDictionary['-currentTab-'],
                limit_to_vis, normalize_at_550nm, light_theme, lang
            )

        # Run-time translation
        elif event in tr.langs:
            lang = tr.langs[event]
            window0 = gui.translate_win0(window0, tab1_loaded, tab1_albedo_note, tab2_vis, lang)
            for prefix, obj_name in (('tab1', tab1_obj_name), ('tab3', tab3_obj_name)):
                state = color_output_state.get(prefix)
                if obj_name is not None and state is not None:
                    color, settings = state
                    update_preview(prefix, color, settings, obj_name)
            if values['-currentTab-'] == 'tab1':
                tab1_displayed_namesDB = db.obj_names_dict(objectsDB, values['tab1_tag_filter'], values['tab1_searched'], lang)
                tab1_displayed_names_tuple = tuple(tab1_displayed_namesDB.keys())
                if tab1_obj_name and values['tab1_searched'] == '':
                    # object name could be not on the list during global search (ValueError) or if no object selected (TypeError)
                    tab1_index = tab1_displayed_names_tuple.index(tab1_obj_name(lang))
                    window['tab1_list'].update(tab1_displayed_names_tuple, set_to_index=tab1_index, scroll_to_index=tab1_index)
                else:
                    window['tab1_list'].update(tab1_displayed_names_tuple)
            if window1:
                window1 = gui.translate_win1(window1, lang)
                tab1_tab3_fig, tab1_tab3_fig_canvas_agg = tab1_tab3_update_plot(
                    tab1_tab3_fig, tab1_tab3_fig_canvas_agg,
                    window0.ReturnValuesDictionary['-currentTab-'],
                    limit_to_vis, normalize_at_550nm, light_theme, lang
                )
            if window2:
                window2 = gui.translate_win2(window2, lang)
                refresh_color_details()
            tab4_update_plot(lang, force=True)
            update_svo_status()

        # Only the main window events
        if window is window0:

            # ------------ Filter catalog background results ------------

            if isinstance(event, tuple) and len(event) == 2 and event[0] == 'tab4_catalog':
                kind = event[1]
                payload = values[event]
                if kind == 'facilities':
                    tab4_facilities = tuple(payload)
                    current_facility = tab4_facility if tab4_facility in tab4_facilities else ''
                    facility_index = tab4_facilities.index(current_facility) if current_facility else None
                    window['tab4_facility'].update(values=tab4_facilities, set_to_index=facility_index)
                    if not current_facility:
                        tab4_facility = tab4_instrument = tab4_band = ''
                        tab4_filter_id = ''
                        window['tab4_instrument'].update(values=())
                        window['tab4_band'].update(values=())
                        window['tab4_filter_id'].update('')
                        tab4_update_plot(lang)
                elif kind == 'instruments':
                    facility, instruments = payload
                    facility_instruments = tab4_catalog.setdefault(facility, {})
                    for instrument in instruments:
                        facility_instruments.setdefault(instrument, ())
                    if facility == tab4_facility:
                        instrument_index = instruments.index(tab4_instrument) if tab4_instrument in instruments else None
                        window['tab4_instrument'].update(values=instruments, set_to_index=instrument_index)
                        if instrument_index is None:
                            tab4_instrument = tab4_band = ''
                            tab4_filter_id = ''
                            window['tab4_band'].update(values=())
                            window['tab4_filter_id'].update('')
                            tab4_update_plot(lang)
                elif kind == 'bands':
                    facility, instrument, bands = payload
                    tab4_catalog.setdefault(facility, {})[instrument] = bands
                    if facility == tab4_facility and instrument == tab4_instrument:
                        band_index = bands.index(tab4_band) if tab4_band in bands else None
                        window['tab4_band'].update(values=bands, set_to_index=band_index)
                        if band_index is None:
                            tab4_band = ''
                            tab4_filter_id = ''
                            window['tab4_filter_id'].update('')
                            tab4_update_plot(lang)
                        else:
                            tab4_filter_id = fc.compose_filter_id(facility, instrument, tab4_band)
                            window['tab4_filter_id'].update(tab4_filter_id)
                rebuild_filter_index()
                update_svo_status()
                continue

            # ------------ Global window events ------------

            if event == tr.gui_ref[lang]:
                if len(refsDB) == 0:
                    sg.popup(tr.gui_no_data_message[lang], title=event, icon=icon, non_blocking=True)
                else:
                    to_show = ''
                    for key, value in refsDB.items():
                        to_show += f'"{key}": {value[0]}\n'
                        for info in value[1:]:
                            to_show += info + '\n'
                        to_show += '\n'
                    sg.popup_scrolled(to_show, title=event, size=(150, 25), icon=icon, non_blocking=True)

            elif event == tr.gui_info[lang]:
                sg.popup(f'{tr.link}\n{tr.auth_info[lang]}', title=event, icon=icon, non_blocking=True)

            elif event == '-ColorSpace-' or event == '-ChromaticAdaptation-':
                # Update color system
                color_system = ac.ColorSystem(values['-ColorSpace-'], values['-ChromaticAdaptation-'])
                if tab4_filter_id:
                    tab4_update_plot(lang, force=True)

            # Checking enabled and disables settings for the new selected tab
            elif event == '-currentTab-':
                current_tab = values['-currentTab-']
                is1tab = current_tab == 'tab1'
                window['-AlbedoModeText-'].update(visible=is1tab)
                window['-AlbedoMode1-'].update(visible=is1tab)
                window['-AlbedoMode2-'].update(visible=is1tab)
                if window2 is not None and current_tab in ('tab1', 'tab3') and format_source != current_tab:
                    format_source = current_tab
                    update_color_details_source(current_tab)
                if current_tab == 'tab4':
                    update_svo_status()

            # ------------ Events in the tab "Database viewer" ------------

            if values['-currentTab-'] == 'tab1':

                if event == 'tab1_(re)load':

                    # Loading of the spectra database
                    objectsDB, refsDB = db.import_DBs(database_folders)
                    tagsDB = db.tag_list(objectsDB)
                    for l in tr.langs.values():
                        namesDB |= {l: db.obj_names_dict(objectsDB, tag='ALL', searched='', lang=l)}

                    if not tab1_loaded:
                        # Setting the default tag on the first loading
                        tab1_tag = default_tag
                        window['tab1_(re)load'].update(tr.gui_reload[lang])
                    else:
                        # Handle the case of a non-existing tag after reloading
                        tab1_tag = values['tab1_tag_filter']
                        if tab1_tag not in tagsDB:
                            tab1_tag = default_tag

                    window['tab1_tag_filter'].update(tab1_tag, values=tagsDB)
                    tab1_displayed_namesDB = db.obj_names_dict(objectsDB, tab1_tag, values['tab1_searched'], lang)
                    tab1_displayed_names_tuple = tuple(tab1_displayed_namesDB.keys())
                    if tab1_loaded and tab1_obj_name and tab1_obj_name(lang) in tab1_displayed_names_tuple:
                        tab1_index = tab1_displayed_names_tuple.index(tab1_obj_name(lang))
                        window['tab1_list'].update(values=tab1_displayed_names_tuple, set_to_index=tab1_index, scroll_to_index=tab1_index)
                    else:
                        window['tab1_list'].update(values=tab1_displayed_names_tuple)

                    tab1_loaded = True

                if values['tab1_list'] != []:
                    # (Check for the availability of the selected object)
                    # For optimization purposes, the cases when some calculations are not required are separated

                    if event in tab1_recalc_body_events:

                        # Getting ObjectName
                        try:
                            tab1_obj_name = namesDB[lang][values['tab1_list'][0]]
                        except KeyError:
                            continue

                        # Spectral data import and processing
                        try:
                            tab1_body = DatabaseEntry(tab1_obj_name, objectsDB[tab1_obj_name])
                        except Exception as error:  # noqa: BLE001
                            # One broken database entry must not abort the GUI.
                            print(f'{type(error).__name__}: {error}')
                            tab1_body = None
                        plot_current = True

                    if event in tab1_recalc_color_events:

                        if tab1_body is None:
                            # Failed object: the rendering stage shows black.
                            tab1_spectrum = None
                            tab1_estimated = None
                            tab1_color_xyz = _black_color_point()
                        else:
                            try:
                                # Apply albedo mode to calculated spectrum
                                tab1_spectrum, tab1_estimated = tab1_body.get_spectrum('geometric' if values['-AlbedoMode1-'] else 'spherical')

                                if values['-SunMultiply0-'] and not tab1_body.is_emissive:
                                    # Multiply by Solar spectrum
                                    tab1_spectrum *= sun_norm

                                # Color calculation
                                tab1_color_xyz = ac.ColorPoint.from_spectral_data(tab1_spectrum)
                            except Exception as error:  # noqa: BLE001
                                print(f'{type(error).__name__}: {error}')
                                tab1_body = None
                                tab1_spectrum = None
                                tab1_estimated = None
                                tab1_color_xyz = _black_color_point()

                    if event in tab1_update_gui_events:

                        # Color postprocessing
                        tab1_color_rgb = tab1_color_xyz.to_color_system(color_system)
                        settings = ac.DisplaySettings(
                            color_system=color_system,
                            gamma_correction=values['-GammaCorrection-'],
                            maximize_brightness=values['-MaximizeBrightness-'] or tab1_estimated is None,
                            scale_factor=_safe_scale_factor(values['-ScaleFactor-']),
                        )
                        tab1_html = update_color_output('tab1', tab1_color_rgb, settings, tab1_obj_name)

                        # Setting of notes
                        tab1_albedo_note = tr.gui_blank_note
                        if tab1_body is not None and not values['-MaximizeBrightness-']:
                            match tab1_estimated:
                                case None:
                                    if not tab1_body.is_emissive:
                                        tab1_albedo_note = tr.gui_no_albedo
                                case True:
                                    tab1_albedo_note = tr.gui_estimated
                        window['tab1_albedo_note'].update(tab1_albedo_note[lang])

                        # Dynamical plotting
                        if window1:
                            tab1_tab3_fig, tab1_tab3_fig_canvas_agg = tab1_tab3_update_plot(
                                tab1_tab3_fig, tab1_tab3_fig_canvas_agg,
                                window0.ReturnValuesDictionary['-currentTab-'],
                                limit_to_vis, normalize_at_550nm, light_theme, lang
                            )

                    # Update synthetic photometry output using the applied Filter ID
                    if event in tab1_update_gui_events and tab1_spectrum is not None:
                        update_synthetic_measurement('tab1', tab1_spectrum, tab1_filter_id)


                if event in ('tab1_tag_filter', 'tab1_searched'):
                    tab1_displayed_namesDB = db.obj_names_dict(objectsDB, values['tab1_tag_filter'], values['tab1_searched'], lang)
                    window['tab1_list'].update(tuple(tab1_displayed_namesDB.keys()))

                elif event == 'tab1_copy_html':
                    if tab1_html:
                        sg.clipboard_set(tab1_html)

                elif event == 'tab1_pin' and values['tab1_list'] != []:
                    if tab1_spectrum is not None and tab1_html is not None:
                        pinned_spectra_and_colors[tab1_spectrum] = tab1_html
                        plot_current = True

                elif event == 'tab1_clear':
                    pinned_spectra_and_colors.clear()
                    plot_current = False
                    if window1:
                        tab1_tab3_fig, tab1_tab3_fig_canvas_agg = tab1_tab3_update_plot(
                            tab1_tab3_fig, tab1_tab3_fig_canvas_agg,
                            window0.ReturnValuesDictionary['-currentTab-'],
                            limit_to_vis, normalize_at_550nm, light_theme, lang
                        )

                elif event == 'tab1_export2text':
                    if len(objectsDB) == 0:
                        sg.popup(tr.gui_no_data_message[lang], title=tr.gui_output[lang], icon=icon, non_blocking=True)
                    else:
                        tab1_export = '\n' + '\t'.join(tr.gui_col[lang]) + '\n' + '_' * 36
                        for obj_name in tab1_displayed_namesDB.values():
                            try:
                                body = DatabaseEntry(obj_name, objectsDB[obj_name])

                                # Setting brightness mode
                                spectrum, estimated = body.get_spectrum('geometric' if values['-AlbedoMode1-'] else 'spherical')

                                if values['-SunMultiply0-'] and not body.is_emissive:
                                    # Multiply by Solar spectrum
                                    spectrum *= sun_norm

                                # Color calculation
                                color = ac.ColorPoint.from_spectral_data(spectrum).to_color_system(color_system)
                            except Exception as error:  # noqa: BLE001
                                # One broken database entry must not abort the export.
                                print(f'{type(error).__name__}: {error}')
                                color = _black_color_point().to_color_system(color_system)
                                estimated = None
                            settings = ac.DisplaySettings(
                                color_system=color_system,
                                gamma_correction=values['-GammaCorrection-'],
                                maximize_brightness=values['-MaximizeBrightness-'] or estimated is None,
                                scale_factor=_safe_scale_factor(values['-ScaleFactor-']),
                            )
                            rgb = tuple(color.to_bit(bit_depth, settings=settings).round(rounding))

                            # Output
                            tab1_export += f'\n{aux.export_colors(rgb)}\t{obj_name(lang)}'
                            if estimated:
                                tab1_export += f'; {tr.gui_estimated[lang]}'

                        sg.popup_scrolled(
                            tab1_export, title=tr.gui_output[lang], size=(100, max(10, min(30, 3+len(objectsDB)))),
                            font=('Consolas', 10), icon=icon, non_blocking=True
                        )

                elif event == 'tab1_folder':
                    if len(objectsDB) == 0:
                        sg.popup(tr.gui_no_data_message[lang], title=tr.gui_output[lang], icon=icon, non_blocking=True)
                    else:
                        generate_table(
                            objectsDB, values['tab1_tag_filter'], color_system, values['-GammaCorrection-'], values['-MaximizeBrightness-'],
                            values['-ScaleFactor-'], values['-AlbedoMode1-'], values['-SunMultiply0-'], values['tab1_folder'], 'png', lang
                        )

            # ------------ Events in the tab "Image processing" ------------

            elif values['-currentTab-'] == 'tab2':

                if isinstance(event, str):

                    if event in ('-typeImage-', '-typeImageRGB-', '-typeImageCube-'):

                        # Getting input data mode name
                        tab2_mode = aux.get_flag_index((values['-typeImage-'], values['-typeImageRGB-'], values['-typeImageCube-']))

                        # Setting the visibility and elements
                        if tab2_mode == 2:
                            # No visible frames in spectral cube mode
                            window['tab2_frames'].update(visible=False)
                        else:
                            # The number of visible frames for RGB image (tab2_mode==1) is 3,
                            # otherwise all possible frames are displayed
                            window['tab2_frames'].update(visible=True)
                            tab2_vis = 3 if tab2_mode else tab2_num
                            for i in range(tab2_num):
                                if i < tab2_vis:
                                    window[f'tab2_band{i}'].update(visible=True)
                                    window[f'tab2_path{i}'].update(visible=values['-typeImage-'])
                                    window[f'tab2_path_text{i}'].update(visible=values['-typeImage-'])
                                    window[f'tab2_rgb_text{i}'].update(visible=values['-typeImageRGB-'])
                                else:
                                    window[f'tab2_band{i}'].update(visible=False)

                        # Setting single file choice
                        tab2_single_file_flag = tab2_mode > 0
                        window['tab2_step2'].update(visible=not tab2_single_file_flag)
                        window['tab2_path'].update(visible=tab2_single_file_flag)
                        window['tab2_path_text'].update(visible=tab2_single_file_flag)

                    if event.startswith('tab2_filter') and event.removeprefix('tab2_filter').isdigit():
                        # Validate every visible field, then refresh the plots.
                        for i in range(tab2_vis):
                            field = f'tab2_filter{i}'
                            _ = validate_filter_id_input(field, values[field])
                        tab2_filters_old = tab2_filters
                        tab2_filters_checklist_old = tab2_filters_checklist
                        tab2_filters, tab2_filters_checklist = parse_tab2_filters(values)
                        tab2_filters_were_updated = not (
                            np.array_equal(tab2_filters_checklist_old, tab2_filters_checklist) and tab2_filters_old == tab2_filters
                        )

                    # Image processing
                    elif event in ('tab2_preview_button', 'tab2_folder'):
                        tab2_filters_old = tab2_filters
                        tab2_filters_checklist_old = tab2_filters_checklist
                        tab2_filters, tab2_filters_checklist = parse_tab2_filters(values)
                        tab2_filters_were_updated = not (
                            np.array_equal(tab2_filters_checklist_old, tab2_filters_checklist) and tab2_filters_old == tab2_filters
                        )
                        # Reading files and formulas to evaluate
                        tab2_files = []
                        tab2_formulas = []
                        for i in range(tab2_vis):
                            if tab2_filters_checklist[i]:
                                tab2_files.append(values[f'tab2_path{i}'])
                                tab2_formulas.append(values[f'tab2_eval{i}'])
                        # Starting the image processing thread. `partial`
                        # captures the event values now: the loop rebinds
                        # them before the worker may actually run.
                        _ = window.start_thread(
                            partial(
                                run_image_parser,
                                image_mode=tab2_mode,
                                preview_flag=event == 'tab2_preview_button',
                                chunks=values['tab2_chunks'],
                                single_file=values['tab2_path'],
                                files=tab2_files,
                                filters=tab2_filters,
                                formulas=tab2_formulas,
                                sun_divide=values['tab2_sun_divide'],
                                sun_multiply=values['tab2_sun_multiply'],
                                photons=values['tab2_photons'],
                                upscale=values['tab2_upscale'],
                                slope_min=values['tab2_slope_min'],
                                slope_max=values['tab2_slope_max'],
                            ),
                            ('tab2_thread', 'End of the image processing thread\n')
                        )

                    # Updating preview image
                    elif tab2_preview is not None and event in tab2_update_gui_events:
                        settings = ac.DisplaySettings(
                            color_system=color_system,
                            gamma_correction=values['-GammaCorrection-'],
                            maximize_brightness=values['-MaximizeBrightness-'],
                            scale_factor=_safe_scale_factor(values['-ScaleFactor-']),
                        )
                        window['tab2_preview'].update(data=ip.color_image_to_bytes(tab2_preview, settings))

                # Getting messages from the image processing thread
                elif event[0] == 'tab2_thread':
                    sg.easy_print(event[1]) # pop-up printing
                    if values[event] is not None:
                        tab2_img = values[event]
                        settings = ac.DisplaySettings(
                            color_system=color_system,
                            gamma_correction=values['-GammaCorrection-'],
                            maximize_brightness=values['-MaximizeBrightness-'],
                            scale_factor=_safe_scale_factor(values['-ScaleFactor-']),
                        )
                        if event[1].endswith('Sending the preview to the main thread'):
                            tab2_preview = tab2_img
                        else:
                            tab2_preview = tab2_img.downscale(img_preview_area)
                            tab2_image_name = f'{values["tab2_folder"]}/TCT_{strftime("%Y-%m-%d_%H-%M-%S")}'
                            tab2_array, _ = tab2_img.render(settings)
                            ip.save_image(tab2_array, values['tab2_format'], tab2_image_name)
                        window['tab2_preview'].update(data=ip.color_image_to_bytes(tab2_preview, settings))

                # Updating filters profile plot
                if event in ('-currentTab-', '-ColorSpace-', '-ChromaticAdaptation-') or tab2_filters_were_updated:
                    tab2_update_plot()


            # ------------ Events in the tab "Blackbody & Redshifts" ------------

            elif values['-currentTab-'] == 'tab3':

                if event in tab3_recalc_spectrum_events:

                    # Spectral data processing and updating surface radiance
                    plot_current = True
                    tab3_spectrum = blackbody_spectrum(ac.visible_range, values['tab3_slider1'], values['tab3_slider2'], values['tab3_slider3'])
                    update_tab3_radiance(tab3_spectrum, tab3_filter_id)
                    tab3_obj_name = ObjectName(str(tab3_spectrum.name))

                if event in tab3_recalc_color_events and tab3_spectrum is not None:

                    # Color calculation
                    tab3_color_xyz = ac.ColorPoint.from_spectral_data(tab3_spectrum)

                if event in tab3_update_gui_events and tab3_obj_name is not None:

                    # Color processing
                    tab3_color_rgb = tab3_color_xyz.to_color_system(color_system)

                    # Checking overexposure limit
                    # In the "maximize brightness" mode it follows the data
                    # else, it's a user input
                    if values['-MaximizeBrightness-']:
                        tab3_overexposure_limit = tab3_color_rgb.spectral_dist.max()
                        window['tab3_overexposure_limit'].update(round(tab3_overexposure_limit, 2))
                        window['tab3_slider4'].update(aux.extended_log10(tab3_overexposure_limit))
                    else:
                        if event == 'tab3_slider4':
                            tab3_overexposure_limit = 10**values['tab3_slider4']
                            window['tab3_overexposure_limit'].update(round(tab3_overexposure_limit, 2))
                        elif event == 'tab3_overexposure_limit':
                            try:
                                tab3_overexposure_limit = float(values['tab3_overexposure_limit'])
                            except ValueError:
                                tab3_overexposure_limit = 0
                            window['tab3_slider4'].update(aux.extended_log10(tab3_overexposure_limit))
                        if tab3_overexposure_limit != 0:
                            tab3_color_rgb.spectral_dist /= tab3_overexposure_limit

                    # Color postprocessing
                    settings = ac.DisplaySettings(
                        color_system=color_system,
                        gamma_correction=values['-GammaCorrection-'],
                        maximize_brightness=values['-MaximizeBrightness-'],
                        scale_factor=_safe_scale_factor(values['-ScaleFactor-']),
                    )
                    tab3_html = update_color_output('tab3', tab3_color_rgb, settings, tab3_obj_name)
                    if tab3_spectrum is not None:
                        update_synthetic_measurement('tab3', tab3_spectrum, tab3_filter_id)

                    # Dynamical plotting
                    if window1:
                        tab1_tab3_fig, tab1_tab3_fig_canvas_agg = tab1_tab3_update_plot(
                            tab1_tab3_fig, tab1_tab3_fig_canvas_agg,
                            window0.ReturnValuesDictionary['-currentTab-'],
                            limit_to_vis, normalize_at_550nm, light_theme, lang
                        )

                elif event == 'tab3_maxtemp_num':
                    window['tab3_slider1'].update(range=(0, int(values['tab3_maxtemp_num'])))

                elif event == 'tab3_in_filter':
                    text = validate_filter_id_input('tab3_in_filter', values['tab3_in_filter'])
                    tab3_filter_id = text if is_complete_filter_id(text) else ''
                    if tab3_filter_id and tab3_spectrum is not None:
                        update_tab3_radiance(tab3_spectrum, tab3_filter_id)
                    else:
                        window['tab3_radiance'].update('—')
                    if window2 is not None and format_source == 'tab3':
                        window2['W2_filter'].update(text)
                        if tab3_filter_id and tab3_spectrum is not None:
                            update_synthetic_measurement('tab3', tab3_spectrum, tab3_filter_id)
                        else:
                            window2['W2_convolved'].update('')

                elif event == 'tab3_copy_html':
                    if tab3_html:
                        sg.clipboard_set(tab3_html)

                elif event == 'tab3_pin':
                    if tab3_spectrum is not None and tab3_html is not None:
                        pinned_spectra_and_colors[tab3_spectrum] = tab3_html
                        plot_current = True

                elif event == 'tab3_clear':
                    pinned_spectra_and_colors.clear()
                    plot_current = False
                    if window1:
                        tab1_tab3_fig, tab1_tab3_fig_canvas_agg = tab1_tab3_update_plot(
                            tab1_tab3_fig, tab1_tab3_fig_canvas_agg,
                            window0.ReturnValuesDictionary['-currentTab-'],
                            limit_to_vis, normalize_at_550nm, light_theme, lang
                        )

            # ------------ Events in the tab "Filter catalog" ------------

            elif values['-currentTab-'] == 'tab4':

                if event == 'tab4_facility':
                    selection = values['tab4_facility']
                    tab4_facility = selection[0] if selection else ''
                    tab4_instrument = tab4_band = ''
                    tab4_filter_id = ''
                    instruments = tuple(tab4_catalog.get(tab4_facility, {}))
                    window['tab4_instrument'].update(values=instruments)
                    window['tab4_band'].update(values=())
                    window['tab4_filter_id'].update('')
                    tab4_update_plot(lang)
                    if tab4_facility:
                        request_catalog('instruments', tab4_facility)

                elif event == 'tab4_instrument':
                    selection = values['tab4_instrument']
                    tab4_instrument = selection[0] if selection else ''
                    tab4_band = ''
                    tab4_filter_id = ''
                    bands = tab4_catalog.get(tab4_facility, {}).get(tab4_instrument, ())
                    window['tab4_band'].update(values=bands)
                    window['tab4_filter_id'].update('')
                    tab4_update_plot(lang)
                    if tab4_facility and tab4_instrument:
                        request_catalog('bands', tab4_facility, tab4_instrument)

                elif event == 'tab4_band':
                    selection = values['tab4_band']
                    tab4_band = selection[0] if selection else ''
                    tab4_filter_id = fc.compose_filter_id(tab4_facility, tab4_instrument, tab4_band)
                    window['tab4_filter_id'].update(tab4_filter_id)
                    tab4_update_plot(lang)

            # A transient current spectrum must not outlive the tab switch.
            if event == '-currentTab-':
                plot_current = True
            if event == '-currentTab-' and window1 and tab1_tab3_fig is not None and tab1_tab3_fig_canvas_agg is not None:
                tab1_tab3_fig, tab1_tab3_fig_canvas_agg = tab1_tab3_update_plot(
                    tab1_tab3_fig, tab1_tab3_fig_canvas_agg,
                    values['-currentTab-'],
                    limit_to_vis, normalize_at_550nm, light_theme, lang
                )
