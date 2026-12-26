""" Responsible for the creation and translation of the graphical interface. """

# FreeSimpleGUI stubs type `update(*args)` incorrectly; widget values are dynamic.
# pyright: reportArgumentType=false, reportCallIssue=false, reportOptionalSubscript=false, reportOptionalMemberAccess=false, reportPossiblyUnboundVariable=false

import platform
from collections.abc import Callable
from time import strftime
from typing import Any

import astrocolor as ac
import FreeSimpleGUI as sg
import numpy as np

import truecolortools.strings as tr
from truecolortools.image_processing import (
    DEFAULT_EXTRAPOLATION_SLOPE_BOUNDS,
    supported_formats,
)

# TCT style colors
main_color = '#3884A9' # HSV 199.65° 66.86% 66.27%
#main_color = '#5D9BBA' # HSV 200.00° 50.00% 72.94% (0.5^1/2.2 = 72.974%)
text_color = '#FFFFFF'
muted_color = '#A3A3A3'
highlight_color = '#5A5A5A'
bg_color = '#333333'
inputON_color = '#424242'
inputOFF_color = '#3A3A3A'

# FreeSimpleGUI custom theme
sg.LOOK_AND_FEEL_TABLE['MaterialDark'] = {
    'BACKGROUND': bg_color, 'TEXT': text_color,
    'INPUT': inputON_color, 'TEXT_INPUT': text_color, 'SCROLL': inputON_color,
    'BUTTON': (text_color, main_color), 'PROGRESS': ('#000000', '#000000'),
    'BORDER': 0, 'SLIDER_DEPTH': 0, 'PROGRESS_DEPTH': 0
}

if platform.system() == 'Windows':
    # to display subscript numbers correctly
    sg.set_options(font=('Segoe UI', 10))


def create_logger(window: sg.Window, key: str) -> Callable[[str, Any], None]:
    """ Creates a function that sends messages to the window main thread """
    def logger(message: str, data: Any = None) -> None:
        window.write_event_value((key, f'{strftime("%H:%M:%S")} {message}'), data)
    return logger

def _readonly_input(value: str, key: str) -> sg.Input:
    """ Creates a text field that can be copied but not edited. """
    return sg.Input(
        value, size=1, readonly=True, expand_x=True, key=key,
        background_color=inputON_color, text_color=text_color,
        disabled_readonly_background_color=inputON_color,
        disabled_readonly_text_color=text_color,
    )

def generate_plot_layout(lang: str, plot_size: tuple[int, int], limit_to_vis: bool, normalize_at_550nm: bool, light_theme: bool):
    """ Window 1 layout generator, the window of plot """
    return [
        [
            sg.Checkbox(tr.limit_to_vis[lang], default=limit_to_vis, enable_events=True, key='W1_limit_to_vis'),
            sg.Push(),
            sg.Checkbox(tr.normalize[lang], default=normalize_at_550nm, enable_events=True, key='W1_normalize'),
            sg.Push(),
            sg.Checkbox(tr.light_theme[lang], default=light_theme, enable_events=True, key='W1_light_theme'),
            sg.Push(),
            sg.InputText(visible=False, enable_events=True, key='W1_path'),
            sg.FileSaveAs(
                tr.gui_save[lang], initial_folder='..',
                file_types=('PNG {png}', 'PDF {pdf}', 'SVG {svg}'), default_extension='.png', key='W1_save'
            )
        ],
        [sg.Canvas(size=plot_size, key='W1_canvas')],
    ]

def generate_format_color_output_layout(lang: str, bit_depth: int, rounding: int):
    """ Layout of the separate window with the format color output settings. """
    return [
        [sg.Text(tr.gui_format_color_output_note[lang], key='W2_note', size=(42, None))],
        [sg.T()],
        [
            sg.Text(tr.gui_color_depth[lang], key='W2_bitDepthText'),
            sg.InputText(str(bit_depth), size=1, expand_x=True, enable_events=True, key='W2_bitDepth'),
        ],
        [
            sg.Text(tr.gui_rnd[lang], key='W2_roundingText'),
            sg.InputText(str(rounding), size=1, expand_x=True, enable_events=True, key='W2_rounding'),
        ],
        [sg.T()],
        [sg.Graph(canvas_size=(220, 44), graph_bottom_left=(0, 0), graph_top_right=(220, 44), background_color=bg_color, key='W2_swatch')],
        [
            sg.Text(tr.gui_html_color[lang], key='W2_htmlText'),
            _readonly_input('', 'W2_html'),
        ],
        [
            sg.Text(tr.gui_rgb[lang], key='W2_rgbText'),
            _readonly_input('', 'W2_rgb'),
        ],
        [sg.T()],
        [sg.Push(), sg.Button(tr.gui_close[lang], key='W2_close'), sg.Push()],
    ]

def generate_menu_bar(lang: str):
    """ Window 0 menu bar generator """
    return [
        [tr.gui_menu[lang], [tr.gui_ref[lang], tr.gui_info[lang], tr.gui_exit[lang]]],
        [tr.gui_language[lang], tuple(tr.langs.keys())],
    ]

def generate_layout(
        circle_size: tuple[int, int],
        filters_plot_size: tuple[int, int],
        img_preview_size: tuple[int, int],
        tab3_overexposure_limit: float,
        color_space: str,
        white_point: str,
        gamma: bool,
        brMax: bool,
        brGeom: bool,
        tab2_num: int,
        lang: str,
        tab1_filter_id: str,
        tab3_filter_id: str,
        facilities: tuple[str, ...] = (),
):
    """ Window 0 layout generator, the main window with tabs """
    title_font = (sg.DEFAULT_FONT[0], 12)
    tags_input_size = 20
    button_size = 30
    browse_size = 10
    slider_size = (20, 15)

    # Filter ID fields are validated on every keystroke against the in-memory
    # local catalog index. Numeric wavelengths keep the existing local
    # monochromatic-filter path. The check only walks sorted IDs and never
    # touches the network, so no Apply buttons are needed.

    settings_column = sg.Column([
        [sg.T()],
        [sg.Push(), sg.Text(tr.gui_settings[lang], font=title_font, key='-settingsTitle-'), sg.Push()],
        [sg.T()],
        [sg.Text(tr.gui_color_space[lang], key='-ColorSpaceText-', tooltip=tr.gui_color_space_tooltip[lang])],
        [
            sg.Combo(
                tuple(ac.ColorSystem.supported_color_spaces.keys()), default_value=color_space, readonly=True,
                expand_x=True, enable_events=True, key='-ColorSpace-', tooltip=tr.gui_color_space_tooltip[lang]
            )
        ],
        [sg.Text(tr.gui_chromatic_adaptation[lang], key='-ChromaticAdaptationText-', tooltip=tr.gui_chromatic_adaptation_tooltip[lang])],
        [
            sg.Combo(
                ('', *ac.ColorSystem.supported_white_points.keys()), default_value=white_point, readonly=True,
                expand_x=True, enable_events=True, key='-ChromaticAdaptation-', tooltip=tr.gui_chromatic_adaptation_tooltip[lang]
            )
        ],
        [sg.T()],
        [sg.Checkbox(tr.gui_gamma_correction[lang], default=gamma, enable_events=True, key='-GammaCorrection-', tooltip=tr.gui_gamma_correction_tooltip[lang])],
        [sg.Checkbox(tr.gui_maximize[lang], enable_events=True, default=brMax, key='-MaximizeBrightness-', tooltip=tr.gui_maximize_tooltip[lang])],
        [
            sg.Text(tr.gui_scale_factor[lang], enable_events=True, key='-ScaleFactorText-', tooltip=tr.gui_scale_factor_tooltip[lang]),
            sg.InputText('1', size=1, expand_x=True, enable_events=True, key='-ScaleFactor-', tooltip=tr.gui_scale_factor_tooltip[lang])
        ],
        [sg.T()],
        [sg.Text(tr.gui_albedo_mode[lang], key='-AlbedoModeText-')],
        [sg.Radio(tr.gui_geom[lang], 'brRadio', enable_events=True, default=brGeom, key='-AlbedoMode1-', tooltip=tr.gui_geom_tooltip[lang])],
        [sg.Radio(tr.gui_sphe[lang], 'brRadio', enable_events=True, default=not brGeom, key='-AlbedoMode2-', tooltip=tr.gui_sphe_tooltip[lang])],
        [sg.T()],
        [sg.Checkbox(tr.gui_sun_multiply_splitted[lang][0], enable_events=True, default=False, key='-SunMultiply0-', tooltip=tr.gui_sun_multiply_tooltip[lang])],
        [sg.Text(tr.gui_sun_multiply_splitted[lang][1], key='-SunMultiply1-', tooltip=tr.gui_sun_multiply_tooltip[lang])],
    ])

    tab1_col1 = [
        #[sg.Push(), sg.Text(tr.gui_database[lang], font=title_font, key='tab1_title1'), sg.Push()],,
        [
            sg.Text(tr.gui_tag_filter[lang], key='tab1_tag_filterN'),
            sg.Combo([], default_value='', size=tags_input_size, readonly=True, expand_x=True, enable_events=True, key='tab1_tag_filter'),
        ],
        [
            sg.Text(tr.gui_search[lang], key='tab1_searchN'),
            sg.InputText('', size=1, disabled_readonly_background_color=inputOFF_color, expand_x=True, enable_events=True, key='tab1_searched'),
        ],
        [sg.Listbox(values=(), enable_events=True, key='tab1_list', expand_x=True, expand_y=True)],
        [sg.Button(button_text=tr.gui_load[lang], size=button_size, key='tab1_(re)load')],
    ]
    tab1_col2 = [
        [sg.Text(font=title_font, key='tab1_title2')],
        [sg.Graph(canvas_size=circle_size, graph_bottom_left=(0, 0), graph_top_right=circle_size, background_color=None, key='tab1_graph')],
        [sg.T(key='tab1_albedo_note')],
        [
            sg.Text(tr.gui_html_color[lang], key='tab1_html_text'),
            _readonly_input('', 'tab1_html'),
        ],
        [
            sg.Text(tr.gui_r_channel[lang], key='tab1_r_text'),
            _readonly_input('', 'tab1_r'),
        ],
        [
            sg.Text(tr.gui_g_channel[lang], key='tab1_g_text'),
            _readonly_input('', 'tab1_g'),
        ],
        [
            sg.Text(tr.gui_b_channel[lang], key='tab1_b_text'),
            _readonly_input('', 'tab1_b'),
        ],
        [
            sg.Input(tab1_filter_id, size=18, expand_x=False, enable_events=True, key='tab1_in_filter'),
            sg.Text(':', key='tab1_filter_colon'),
            _readonly_input('', 'tab1_convolved'),
        ],
        [sg.Button(button_text=tr.gui_format_color_output[lang], size=button_size, key='tab1_format_output')],
        [sg.T()],
        [sg.Button(button_text=tr.gui_spectral_plot[lang], size=button_size, key='tab1_plot')],
        [sg.Button(button_text=tr.gui_pin[lang], size=button_size, key='tab1_pin')],
        [sg.Button(button_text=tr.gui_clear[lang], size=button_size, key='tab1_clear')],
        [sg.T()],
        [sg.Button(button_text=tr.gui_export2text[lang], size=button_size, key='tab1_export2text')],
        [
            sg.Input(enable_events=True, key='tab1_folder', visible=False),
            sg.FolderBrowse(
                button_text=tr.gui_export2table[lang], size=button_size,
                initial_folder='..', key='tab1_export2table'
            ),
        ],
    ]

    def frame(num: int, lang: str):
        n = str(num)
        try:
            rgb_text = sg.Text(tr.gui_RGBcolors[lang][num], key='tab2_rgb_text'+n)
        except IndexError:
            rgb_text = sg.Text(key='tab2_rgb_text'+n)
        l = [
            [
                sg.Input(enable_events=True, size=1, key='tab2_path'+n, expand_x=True, visible=False),
                # size=1 is VERY important to make column be depended on the max length of filter file names
                # Depending on the radio box, FileBrowse or label is displayed below
                sg.FileBrowse(button_text=tr.gui_browse[lang], size=browse_size, key='tab2_path_text'+n, visible=False),
                # No need to use initial_folder='..' in the FileBrowse to make the path dynamic between the frames
                rgb_text,
            ],
            [
                sg.Text(tr.gui_filter_or_nm[lang], key='tab2_filter_text'+n),
                sg.Input('', size=1, expand_x=True, enable_events=True, key='tab2_filter'+n)
            ],
            [
                sg.Text(tr.gui_evaluate[lang], key='tab2_eval_text'+n, tooltip=tr.gui_evaluate_tooltip[lang]),
                sg.Input('x', size=1, key='tab2_eval'+n, expand_x=True)
            ],
        ]
        return sg.Frame(f'{tr.gui_band[lang]} {num+1}', l, key='tab2_band'+n, visible=num<3, expand_x=True)

    tab2_frames = [[frame(i, lang)] for i in range(tab2_num)]
    tab2_col1 = [
        #[sg.Push(), sg.Text(tr.gui_input[lang], font=title_font, key='tab2_title1'), sg.Push()],
        [sg.Text(tr.gui_step1[lang], key='tab2_step1')],
        [sg.Radio(tr.gui_datatype[lang][0], 'DataTypeRadio', enable_events=True, key='-typeImage-')],
        [sg.Radio(tr.gui_datatype[lang][1], 'DataTypeRadio', enable_events=True, key='-typeImageRGB-', default=True)],
        [sg.Radio(tr.gui_datatype[lang][2], 'DataTypeRadio', enable_events=True, key='-typeImageCube-')],
        [
            sg.Text(tr.gui_step2[lang], key='tab2_step2', visible=False),
            # or image input
            sg.Input(enable_events=True, size=1, key='tab2_path', expand_x=True),
            sg.FileBrowse(
                button_text=tr.gui_browse[lang], size=browse_size,
                initial_folder='..', key='tab2_path_text'
            ),
        ],
        [sg.Column(tab2_frames, scrollable=True, vertical_scroll_only=True, key='tab2_frames', expand_x=True, expand_y=True)],
    ]
    tab2_col2_1 = [
        [sg.Checkbox(tr.gui_sun_divide[lang], key='tab2_sun_divide', tooltip=tr.gui_sun_divide_tooltip[lang])],
        [sg.Checkbox(tr.gui_sun_multiply[lang], key='tab2_sun_multiply', tooltip=tr.gui_sun_multiply_tooltip[lang])],
        [sg.Checkbox(tr.gui_photons[lang], key='tab2_photons', tooltip=tr.gui_photons_tooltip[lang])],
        #[sg.Checkbox(tr.gui_autoalign[lang], key='tab2_autoalign')],
    ]
    tab2_col2_2 = [
        [sg.Checkbox(tr.gui_upscale[lang], default=False, key='tab2_upscale', tooltip=tr.gui_upscale_tooltip[lang])],
        [
            sg.Text(tr.gui_chunks[lang], key='tab2_chunks_text', tooltip=tr.gui_chunks_tooltip[lang]),
            sg.Input('1', size=4, key='tab2_chunks'),
        ],
        [
            sg.Text(tr.gui_slope_bounds[lang], key='tab2_slope_bounds_text', tooltip=tr.gui_slope_bounds_tooltip[lang]),
            sg.Input(
                f'{DEFAULT_EXTRAPOLATION_SLOPE_BOUNDS[0]:g}', size=4,
                key='tab2_slope_min', tooltip=tr.gui_slope_bounds_tooltip[lang]
            ),
            sg.Input(
                f'{DEFAULT_EXTRAPOLATION_SLOPE_BOUNDS[1]:g}', size=4,
                key='tab2_slope_max', tooltip=tr.gui_slope_bounds_tooltip[lang]
            ),
        ],
    ]
    tab2_col2 = [
        #[sg.Push(), sg.Text(tr.gui_output[lang], font=title_font, key='tab2_title2'), sg.Push()],
        [sg.Canvas(size=filters_plot_size, key='tab2_canvas')],
        [
            sg.Column(tab2_col2_1, expand_x=True, expand_y=False), sg.VSeperator(),
            sg.Column(tab2_col2_2, expand_x=True, expand_y=False)
        ],
        [sg.T()],
        [sg.Push(), sg.Image(background_color='black', size=img_preview_size, key='tab2_preview'), sg.Push()],
        [sg.Push(), sg.Button(tr.gui_preview[lang], size=button_size, key='tab2_preview_button'), sg.Push()],
        [
            sg.Push(),
            sg.Input(enable_events=True, key='tab2_folder', visible=False),
            sg.FolderBrowse(
                button_text=tr.gui_process[lang], size=button_size,
                initial_folder='..', key='tab2_process_button'
            ),
            sg.Push(),
        ],
        [
            sg.Push(),
            sg.Text(tr.gui_format[lang], key='tab2_format_text'),
            sg.Combo(
                supported_formats, default_value='PNG int8', readonly=True,
                expand_x=False, enable_events=True, key='tab2_format'
            ),
            sg.Push(),
        ],
    ]

    tab3_col1 = [
        #[sg.Push(), sg.Text(tr.gui_input[lang], font=title_font, key='tab3_title1'), sg.Push()],
        [sg.Push(), sg.Text('max ='), sg.InputText('20000', size=8, enable_events=True, key='tab3_maxtemp_num'), sg.Text('K')],
        [
            sg.Text(tr.gui_temp[lang], justification='right', size=18, key='tab3_temp'),
            sg.Slider(range=(0, 20000), default_value=0, resolution=10, orientation='h', size=slider_size, enable_events=True, key='tab3_slider1', expand_x=True)
        ],
        [
            sg.Text(tr.gui_velocity[lang], justification='right', size=18, key='tab3_velocity'),
            sg.Slider(range=(-1, 1), default_value=0, resolution=0.01, orientation='h', size=slider_size, enable_events=True, key='tab3_slider2', expand_x=True)
        ],
        [
            sg.Text(tr.gui_vII[lang], size=18, justification='right', key='tab3_vII'),
            sg.Slider(range=(0, 1), default_value=0, resolution=0.01, orientation='h', size=slider_size, enable_events=True, key='tab3_slider3', expand_x=True)
        ],
        [sg.T()],
        [sg.T()],
        [sg.Push(), sg.Text(tr.gui_exposure_settings[lang], font=title_font, key='tab3_exposure_settings'), sg.Push()],
        [
            sg.Text(tr.gui_radiance[lang], key='tab3_radiance_text'),
            sg.Text('0', size=12, justification='center', key='tab3_radiance'),
            sg.Text(tr.gui_dimension[lang], key='tab3_dimension1'),
            sg.Text(tr.gui_in_filter[lang], key='tab3_in_filter_text'),
            sg.Input(tab3_filter_id, size=12, expand_x=True, enable_events=True, key='tab3_in_filter'),
        ],
        [
            sg.Text(tr.gui_overexposure_limit[lang], key='tab3_overexposure_text'),
            sg.Input(str(tab3_overexposure_limit), size=16, enable_events=True, key='tab3_overexposure_limit'),
            sg.Text(tr.gui_dimension[lang], key='tab3_dimension2'),
        ],
        [
            sg.Slider(range=(0.0001, 10), default_value=np.log10(tab3_overexposure_limit), resolution=0.01, orientation='h',
            size=slider_size, disable_number_display=True, enable_events=True, key='tab3_slider4', expand_x=True)
        ],
    ]
    tab3_col2 = [
        [sg.Text(font=title_font, key='tab3_title2')],
        [sg.Graph(canvas_size=circle_size, graph_bottom_left=(0, 0), graph_top_right=circle_size, background_color=None, key='tab3_graph')],
        [sg.T()],
        [
            sg.Text(tr.gui_html_color[lang], key='tab3_html_text'),
            _readonly_input('', 'tab3_html'),
        ],
        [
            sg.Text(tr.gui_r_channel[lang], key='tab3_r_text'),
            _readonly_input('', 'tab3_r'),
        ],
        [
            sg.Text(tr.gui_g_channel[lang], key='tab3_g_text'),
            _readonly_input('', 'tab3_g'),
        ],
        [
            sg.Text(tr.gui_b_channel[lang], key='tab3_b_text'),
            _readonly_input('', 'tab3_b'),
        ],
        [sg.Button(button_text=tr.gui_format_color_output[lang], size=button_size, key='tab3_format_output')],
        [sg.T()],
        [sg.Button(button_text=tr.gui_spectral_plot[lang], size=button_size, key='tab3_plot')],
        [sg.Button(button_text=tr.gui_pin[lang], size=button_size, key='tab3_pin')],
        [sg.Button(button_text=tr.gui_clear[lang], size=button_size, key='tab3_clear')],
    ]

    tab4_col1 = [
        [sg.Text(tr.gui_select_facility[lang], font=title_font, key='tab4_facility_text')],
        [sg.Listbox(facilities, size=(22, 18), enable_events=True, expand_x=True, expand_y=True, key='tab4_facility')],
    ]
    tab4_col2 = [
        [sg.Text(tr.gui_select_instrument[lang], font=title_font, key='tab4_instrument_text')],
        [sg.Listbox((), size=(22, 18), enable_events=True, expand_x=True, expand_y=True, key='tab4_instrument')],
    ]
    tab4_col3 = [
        [sg.Text(tr.gui_select_band[lang], font=title_font, key='tab4_band_text')],
        [sg.Listbox((), size=(22, 18), enable_events=True, expand_x=True, expand_y=True, key='tab4_band')],
    ]
    tab4_col4 = [
        [sg.Text(tr.gui_filter_preview[lang], font=title_font, key='tab4_preview_text')],
        [sg.Canvas(size=filters_plot_size, key='tab4_canvas')],
        [sg.T()],
        [sg.Text(tr.gui_copy_filter_id[lang], key='tab4_filter_id_text')],
        [
            sg.Input(
                '', size=1, readonly=True, expand_x=True, key='tab4_filter_id',
                background_color=inputON_color, text_color=text_color,
                disabled_readonly_background_color=inputON_color,
                disabled_readonly_text_color=text_color,
            ),
        ],
        [sg.T()],
        [
            sg.Text(tr.gui_svo_status[lang], key='tab4_status_text', tooltip=tr.svo_fps_full_name),
            sg.Text('', key='tab4_status'),
        ],
    ]

    tab1 = [
        [
            sg.Column(tab1_col1, expand_x=True, expand_y=True, element_justification='center'),
            sg.VSeperator(),
            sg.Column(tab1_col2, expand_x=True, expand_y=True, element_justification='center'),
        ]
    ]
    tab2 = [
        [
            sg.Column(tab2_col1, expand_x=True, expand_y=True),
            sg.VSeperator(),
            sg.Column(tab2_col2, expand_x=True, expand_y=True),
        ]
    ]
    tab3 = [
        [
            sg.Column(tab3_col1, expand_x=True, expand_y=True),
            sg.VSeperator(),
            sg.Column(tab3_col2, expand_x=True, expand_y=True, element_justification='center'),
        ]
    ]
    tab4 = [
        [
            sg.Column(tab4_col1, expand_x=True, expand_y=True),
            sg.Column(tab4_col2, expand_x=True, expand_y=True),
            sg.Column(tab4_col3, expand_x=True, expand_y=True),
            sg.Column(tab4_col4, expand_x=True, expand_y=True),
        ],
    ]
    tabs = sg.TabGroup([[
            sg.Tab(tr.gui_tabs[lang][0], tab1, key='tab1'),
            sg.Tab(tr.gui_tabs[lang][1], tab2, key='tab2'),
            sg.Tab(tr.gui_tabs[lang][2], tab3, key='tab3'),
            sg.Tab(tr.gui_tabs[lang][3], tab4, key='tab4')
    ]], expand_x=True, expand_y=True, enable_events=True, key='-currentTab-')
    return [
        [sg.Menu(generate_menu_bar(lang), key='menu')],
        [sg.vtop(settings_column), tabs]
    ]


def translate_win0(window: sg.Window, tab1_loaded: bool, tab1_albedo_note: dict[str, str], tab2_vis: int, lang: str):
    window['menu'].update(generate_menu_bar(lang))
    window['tab1'].update(title=tr.gui_tabs[lang][0])
    window['tab2'].update(title=tr.gui_tabs[lang][1])
    window['tab3'].update(title=tr.gui_tabs[lang][2])
    window['tab4'].update(title=tr.gui_tabs[lang][3])
    window['-settingsTitle-'].update(tr.gui_settings[lang])
    window['-ColorSpaceText-'].update(tr.gui_color_space[lang])
    window['-ChromaticAdaptationText-'].update(tr.gui_chromatic_adaptation[lang])
    window['-GammaCorrection-'].update(text=tr.gui_gamma_correction[lang])
    window['-MaximizeBrightness-'].update(text=tr.gui_maximize[lang])
    window['-ScaleFactorText-'].update(tr.gui_scale_factor[lang])
    window['-AlbedoModeText-'].update(tr.gui_albedo_mode[lang])
    window['-AlbedoMode1-'].update(text=tr.gui_geom[lang])
    window['-AlbedoMode2-'].update(text=tr.gui_sphe[lang])
    window['-SunMultiply0-'].update(text=tr.gui_sun_multiply_splitted[lang][0])
    window['-SunMultiply1-'].update(tr.gui_sun_multiply_splitted[lang][1])
    #window['tab1_title1'].update(tr.gui_database[lang])
    #window['tab1_title2'].update(tr.gui_output[lang])
    window['tab1_tag_filterN'].update(tr.gui_tag_filter[lang])
    window['tab1_searchN'].update(tr.gui_search[lang])
    window['tab1_(re)load'].update(tr.gui_reload[lang] if tab1_loaded else tr.gui_load[lang])
    window['tab1_albedo_note'].update(tab1_albedo_note[lang])
    window['tab1_html_text'].update(tr.gui_html_color[lang])
    window['tab1_r_text'].update(tr.gui_r_channel[lang])
    window['tab1_g_text'].update(tr.gui_g_channel[lang])
    window['tab1_b_text'].update(tr.gui_b_channel[lang])
    window['tab1_format_output'].update(tr.gui_format_color_output[lang])
    window['tab1_plot'].update(tr.gui_spectral_plot[lang])
    window['tab1_pin'].update(tr.gui_pin[lang])
    window['tab1_clear'].update(tr.gui_clear[lang])
    window['tab1_export2text'].update(tr.gui_export2text[lang])
    window['tab1_export2table'].update(tr.gui_export2table[lang])
    #window['tab2_title1'].update(tr.gui_input[lang])
    #window['tab2_title2'].update(tr.gui_output[lang])
    window['tab2_step1'].update(tr.gui_step1[lang])
    window['-typeImage-'].update(text=tr.gui_datatype[lang][0])
    window['-typeImageRGB-'].update(text=tr.gui_datatype[lang][1])
    window['-typeImageCube-'].update(text=tr.gui_datatype[lang][2])
    window['tab2_rgb_text0'].update(tr.gui_RGBcolors[lang][0])
    window['tab2_rgb_text1'].update(tr.gui_RGBcolors[lang][1])
    window['tab2_rgb_text2'].update(tr.gui_RGBcolors[lang][2])
    window['tab2_step2'].update(tr.gui_step2[lang])
    window['tab2_path_text'].update(tr.gui_browse[lang])
    for i in range(tab2_vis):
        window['tab2_band'+str(i)].update(f'{tr.gui_band[lang]} {i+1}')
        window['tab2_filter_text'+str(i)].update(tr.gui_filter_or_nm[lang])
        window['tab2_path_text'+str(i)].update(tr.gui_browse[lang])
        window['tab2_eval_text'+str(i)].update(tr.gui_evaluate[lang])
    window['tab2_sun_divide'].update(text=tr.gui_sun_divide[lang])
    window['tab2_sun_multiply'].update(text=tr.gui_sun_multiply[lang])
    window['tab2_photons'].update(text=tr.gui_photons[lang]) #, tooltip=tr.gui_photons_tooltip[lang]) # doesn't work
    #window['tab2_autoalign'].update(text=tr.gui_autoalign[lang])
    #window['tab2_plotpixels'].update(text=tr.gui_plotpixels[lang])
    window['tab2_upscale'].update(text=tr.gui_upscale[lang])
    window['tab2_chunks_text'].update(tr.gui_chunks[lang])
    window['tab2_slope_bounds_text'].update(tr.gui_slope_bounds[lang])
    window['tab2_preview_button'].update(tr.gui_preview[lang])
    window['tab2_process_button'].update(tr.gui_process[lang])
    window['tab2_format_text'].update(tr.gui_format[lang])
    #window['tab3_title1'].update(tr.gui_input[lang])
    #window['tab3_title2'].update(tr.gui_output[lang])
    window['tab3_temp'].update(tr.gui_temp[lang])
    window['tab3_velocity'].update(tr.gui_velocity[lang])
    window['tab3_vII'].update(tr.gui_vII[lang])
    window['tab3_exposure_settings'].update(tr.gui_exposure_settings[lang])
    window['tab3_radiance_text'].update(tr.gui_radiance[lang])
    window['tab3_dimension1'].update(tr.gui_dimension[lang])
    window['tab3_overexposure_text'].update(tr.gui_overexposure_limit[lang])
    window['tab3_dimension2'].update(tr.gui_dimension[lang])
    window['tab3_in_filter_text'].update(tr.gui_in_filter[lang])
    window['tab3_html_text'].update(tr.gui_html_color[lang])
    window['tab3_r_text'].update(tr.gui_r_channel[lang])
    window['tab3_g_text'].update(tr.gui_g_channel[lang])
    window['tab3_b_text'].update(tr.gui_b_channel[lang])
    window['tab3_format_output'].update(tr.gui_format_color_output[lang])
    window['tab3_plot'].update(tr.gui_spectral_plot[lang])
    window['tab3_pin'].update(tr.gui_pin[lang])
    window['tab3_clear'].update(tr.gui_clear[lang])
    window['tab4_facility_text'].update(tr.gui_select_facility[lang])
    window['tab4_instrument_text'].update(tr.gui_select_instrument[lang])
    window['tab4_band_text'].update(tr.gui_select_band[lang])
    window['tab4_preview_text'].update(tr.gui_filter_preview[lang])
    window['tab4_filter_id_text'].update(tr.gui_copy_filter_id[lang])
    window['tab4_status_text'].update(tr.gui_svo_status[lang])
    return window

def translate_win1(window: sg.Window, lang: str):
    window.set_title(tr.plot_window_title[lang])
    window['W1_limit_to_vis'].update(text=tr.limit_to_vis[lang])
    window['W1_normalize'].update(text=tr.normalize[lang])
    window['W1_light_theme'].update(text=tr.light_theme[lang])
    window['W1_save'].update(tr.gui_save[lang])
    return window

def translate_win2(window: sg.Window, lang: str):
    window.set_title(tr.gui_formatting[lang])
    window['W2_note'].update(tr.gui_format_color_output_note[lang])
    window['W2_bitDepthText'].update(tr.gui_color_depth[lang])
    window['W2_roundingText'].update(tr.gui_rnd[lang])
    window['W2_htmlText'].update(tr.gui_html_color[lang])
    window['W2_rgbText'].update(tr.gui_rgb[lang])
    window['W2_close'].update(tr.gui_close[lang])
    return window
