""" Provides a table generation function, generate_table(). """
import unicodedata
from math import ceil, floor, sqrt
from time import strftime
from warnings import catch_warnings, simplefilter

import astrocolor as ac
import numpy as np
from PIL import Image, ImageDraw, ImageFont

import truecolortools.auxiliary as aux
import truecolortools.database as db
import truecolortools.strings as tr
from truecolortools.core import DatabaseEntry, sun_norm
from truecolortools.font_loader import FontStyle, get_style_font, needs_fallback


def _text_font(
    style: FontStyle, size: int, *texts: str,
) -> ImageFont.FreeTypeFont:
    return get_style_font(style, size, fallback=needs_fallback(*texts))


def _is_rtl(text: str) -> bool:
    for char in text:
        direction = unicodedata.bidirectional(char)
        if direction in ('R', 'AL'):
            return True
        if direction == 'L':
            return False
    return False


def _process_object(
    obj_name: db.ObjectName,
    content: dict,
    color_system: ac.ColorSystem,
    gamma_correction: bool,
    maximize_brightness: bool,
    scale_factor: float,
    geom_albedo: bool,
    sun_multiply: bool,
) -> tuple[DatabaseEntry | None, np.ndarray | None, bool | None]:
    """ Loads an object's spectrum and color, printing compact diagnostics. """
    body: DatabaseEntry | None = None
    color_array: np.ndarray | None = None
    estimated: bool | None = None
    error_message = None
    with catch_warnings(record=True) as caught_warnings:
        # Keep existing filters (e.g. LowOverlapWarning) while recording
        # every emitted warning for compact per-object reporting.
        simplefilter('always', append=True)
        try:
            body = DatabaseEntry(obj_name, content)
            spectrum, estimated = body.get_spectrum('geometric' if geom_albedo else 'spherical')

            if sun_multiply and not body.is_emissive:
                # Multiply by Solar spectrum
                spectrum *= sun_norm

            # Color calculation
            color = ac.ColorPoint.from_spectral_data(spectrum).to_color_system(color_system)
            settings = ac.DisplaySettings(
                color_system=color_system,
                gamma_correction=gamma_correction,
                maximize_brightness=maximize_brightness or estimated is None,
                scale_factor=scale_factor,
            )
            color_array, _ = color.render(settings)
        except Exception as error:  # noqa: BLE001
            # One broken database entry must not abort the whole table.
            error_message = f'{type(error).__name__}: {error}'
            body = None
            color_array = None
    if warning_names := dict.fromkeys(
        w.category.__name__ for w in caught_warnings
    ):
        print(f'{obj_name}: {", ".join(warning_names)}')
    if error_message is not None:
        print(f'{obj_name}: {error_message}')
    return body, color_array, estimated


def generate_table(
        objectsDB: dict, tag: str, color_system: ac.ColorSystem, gamma_correction: bool, maximize_brightness: bool,
        scale_factor: float, geom_albedo: bool, sun_multiply: bool, folder: str, extension: str, lang: str
    ):
    """ Creates and saves a table of colored squares for each spectral data unit that has the specified tag """
    displayed_namesDB = db.obj_names_list(objectsDB, tag)
    l = len(displayed_namesDB)
    notes = db.notes_list(displayed_namesDB, lang)
    notes_flag = bool(notes)
    tag = tag.split('/')[-1] # then only the last category is used
    try:
        scale_factor = max(0, float(scale_factor))
    except ValueError:
        scale_factor = 1

    # Constructing info column contents
    brMode = tr.table_chromaticity if maximize_brightness else (tr.gui_geom if geom_albedo else tr.gui_sphe)
    chromatic_adaptation = color_system.white_point_name if color_system.white_point_name else tr.table_bool_indicator[lang][0]
    info_list = [
        f'{l}/{len(objectsDB)} {tr.table_objects_number[lang]}',
        f'{tr.gui_color_space[lang]}: {color_system.color_space_name}',
        f'{tr.gui_chromatic_adaptation[lang]}: {chromatic_adaptation}',
        f'{tr.gui_gamma_correction[lang]}: {tr.table_bool_indicator[lang][gamma_correction]}',
        f'{tr.table_brightness_mode[lang]}: {brMode[lang]}'
    ]
    if sun_multiply:
        info_list.append(tr.table_sun_multiply[lang])
    if scale_factor != 1:
        info_list.append(f'{tr.table_scale_factor[lang]}: {scale_factor}')
    info_list.append(tr.link)
    notes_per_column = len(info_list)
    title_text = tag.join(tr.table_title[lang])

    # Text sizes
    name_size = 36
    object_size = 20
    help_size = 18
    help_step = 5 + help_size
    note_size = 16
    note_step = 4 + note_size
    small_size = 13
    # References must stay narrow in every table language.
    reference_font = get_style_font('extra_condensed_light', small_size)

    # Layout
    border_space = 20
    tiny_space = 2
    rounding_radius = 5
    half_square = 61 # half of the grid width
    r_square = half_square - tiny_space # half of the square width
    r_active = r_square - tiny_space # half of area, available for text
    ref_maxW = 1.5 * r_active # the limit reference width is 3/4 of the active space

    # Selecting the number of columns so that the bottom row is as full as possible
    col_num = sqrt(1.5*l) # strives for a 3:2 aspect ratio
    col_num_option1 = floor(col_num)
    fullness_option1 = fullness(col_num_option1, l)
    col_num_option2 = ceil(col_num)
    fullness_option2 = fullness(col_num_option2, l)
    col_num = (col_num_option1, col_num_option2)[bool(fullness_option1 < fullness_option2)]

    # Calculating grid widths
    min_obj_to_scale = 3 + int(notes_flag) * 2
    objects_per_row = max(min_obj_to_scale, col_num)
    w_table = 2*half_square*objects_per_row
    w = 2*tiny_space + w_table # total image width
    w0 = tiny_space + border_space

    # text brightness formula: br = 255 * (x^(1/2.2))
    # here x = 0.75, br = 224
    info_colors = [(224, 224, 224)] * notes_per_column
    info_colors[-1] = (0, 200, 255) # the link
    info_fonts = [
        _text_font('condensed_regular', note_size, info_text)
        for info_text in info_list
    ]
    if notes_flag:
        w1 = int(w * 0.618034) # golden ratio for the info column
        w1 = min(
            w1,
            w-w0-max(
                width(info_text, info_font)
                for info_text, info_font in zip(info_list, info_fonts)
            ),
        )
    else:
        w1 = w0

    # Multiline title
    title_font = _text_font('normal_bold', name_size, title_text)
    title_lines = line_splitter(title_text, title_font, w_table-2*border_space)
    title = '\n'.join(title_lines)
    name_size *= len(title_lines)

    # Notes calculations
    notes_numbered: list[str] = []
    notes_fonts: list[ImageFont.FreeTypeFont] = []
    w_notes = 0
    if notes_flag:
        notes_numbered = [f'{aux.superscript(note_num+1)} {note}' for note_num, note in enumerate(notes)]
        notes_fonts = [
            _text_font('condensed_regular', note_size, note_text)
            for note_text in notes_numbered
        ]
        w_notes = w0 + max(
            width(note_text, note_font)
            for note_text, note_font in zip(notes_numbered, notes_fonts)
        ) # notes columns width
        notes_columns_num = (w1 - w0) // w_notes # max possible number of columns
        if notes_per_column * notes_columns_num < len(notes):
            notes_per_column = round(len(notes) // notes_columns_num + 1)

    # Calculating grid heights
    h0 = border_space + name_size
    h1 = h0 + 2*half_square * ceil(l / objects_per_row) + border_space//2
    h2 = h1 + help_step
    h = h1 + help_step + notes_per_column*note_step + border_space//2 # total image height

    # Calculating squircles positions
    l_range = np.arange(l)
    columns = l_range % objects_per_row
    if tr.lang_rtl[lang]:
        columns = objects_per_row - 1 - columns
    centers_x = tiny_space + half_square + 2*half_square * columns
    centers_y = h0 + half_square + 2*half_square * (l_range/objects_per_row).astype('int')

    # Creating of background of colored squircles
    arr = np.zeros((h, w, 3))
    shapes = (
        aux.higher_dim(generate_squircle_contour(r_square+1, rounding_radius, 2), times=3, axis=2),
        aux.higher_dim(generate_squircle(r_square, rounding_radius), times=3, axis=2)
    )
    text_colors = (
        (0, 0, 0),
        (255, 255, 255)
    )
    is_white_text = np.empty(l, dtype='bool')
    object_notes = []

    for n, obj_name in enumerate(displayed_namesDB):

        # Spectral data import and processing
        body, color_array, estimated = _process_object(
            obj_name,
            objectsDB[obj_name],
            color_system,
            gamma_correction,
            maximize_brightness,
            scale_factor,
            geom_albedo,
            sun_multiply,
        )

        # Setting of notes and shape
        if body is None or color_array is None:
            # Failed object: keep the cell plain black like filter fallback.
            is_filled = True
            object_notes.append(None)
            is_white_text[n] = True
            object_color = 0.
        elif body.error is not None:
            # The entry references an unavailable filter. DatabaseEntry has
            # already reported it; keep the cell plain black.
            is_filled = True
            object_notes.append(None)
            is_white_text[n] = True
            object_color = 0.
        else:
            is_filled = True
            if maximize_brightness or body.is_emissive:
                object_notes.append(None)
            else:
                match estimated:
                    case True:
                        object_notes.append(tr.table_estimated[lang])
                    case False:
                        object_notes.append(None)
                    case None:
                        is_filled = False
                        object_notes.append(tr.table_no_albedo[lang])

            # Setting object and text colors
            if np.any(color_array):
                if is_filled:
                    object_color = color_array
                    is_white_text[n] = aux.use_white_text(color_array)
                else:
                    object_color = color_array / color_array.mean() / 3
                    is_white_text[n] = True
            else:
                # error handling
                object_color = 1/3
                is_white_text[n] = True

        # Placing object template into the image template
        center_x = centers_x[n]
        center_y = centers_y[n]
        r_sq = r_square if is_filled else r_square+1
        arr[center_y-r_sq:center_y+r_sq, center_x-r_sq:center_x+r_sq, :] = shapes[is_filled] * object_color

    # Creating of image template
    img = Image.fromarray(aux.to_rgb_uint8(arr))
    draw = ImageDraw.Draw(img)
    draw.multiline_text(
        xy=(int(w/2), int(h0/2)), text=title, fill=(255, 255, 255),
        font=title_font, anchor='mm', align='center', spacing=0
    )

    rtl = tr.lang_rtl[lang]
    # Start side = left for LTR, right for RTL; end side is the opposite.
    start_anchor = 'ra' if rtl else 'la'
    end_anchor = 'la' if rtl else 'ra'
    start_align = 'right' if rtl else 'left'
    end_align = 'left' if rtl else 'right'
    start_dx = r_active if rtl else -r_active
    end_dx = -start_dx
    end_bottom_anchor = 'ls' if rtl else 'rs'
    notes_x = w - w0 if rtl else w0
    notes_column_step = -w_notes if rtl else w_notes
    info_x = w - w1 if rtl else w1

    # Notes writing
    if notes_flag:
        notes_help_font = _text_font(
            'condensed_bold', help_size, tr.table_notes[lang],
        )
        draw.text((notes_x, h1), tr.table_notes[lang], fill=(230, 230, 230), font=notes_help_font, anchor=start_anchor) # x = 0.8, br = 230
        for note_num, (note_text, note_font) in enumerate(zip(notes_numbered, notes_fonts)): # x = 0.5, br = 186
            draw.text(
                xy=(notes_x + notes_column_step * (note_num // notes_per_column), h2 + note_step * (note_num % notes_per_column)),
                text=note_text, fill=(186, 186, 186), font=note_font, anchor=start_anchor
            )

    # Info writing
    info_help_font = _text_font(
        'condensed_bold', help_size, tr.table_info[lang],
    )
    draw.text((info_x, h1), tr.table_info[lang], fill=(230, 230, 230), font=info_help_font, anchor=start_anchor) # x = 0.8, br = 230
    for info_num, info_text in enumerate(info_list):
        draw.text(
            xy=(info_x, h2+note_step*info_num), text=info_text,
            fill=info_colors[info_num], font=info_fonts[info_num], anchor=start_anchor
        )

    # Labeling the template
    for n, obj_name in enumerate(displayed_namesDB):
        center_x = centers_x[n]
        center_y = centers_y[n]

        text_color = text_colors[int(is_white_text[n])]

        if (object_note := object_notes[n]) is not None:
            object_note_font = _text_font(
                'extra_condensed_light', small_size, object_note,
            )
            draw.text(
                (center_x+end_dx, center_y+r_active), object_note,
                text_color, object_note_font,
                anchor=end_bottom_anchor, align=end_align,
            )

        name = obj_name.name(lang)

        workaround_shift = 3
        # (it is not possible to use "lt" and "rt" anchors for multiline text
        # https://pillow.readthedocs.io/en/stable/handbook/text-anchors.html)

        ref_len = 0 # to avoid intersections with indices in the left corner
        if obj_name.reference:
            ref = obj_name.reference
            if ',' in ref:
                # checking multiple references, no more than 3 are supported!
                refs = [check_ref(i, reference_font, ref_maxW) for i in ref.split(',', 2)]
                ref = '\n'.join(refs)
                ref_len = width(refs[0], reference_font)
            elif len(ref) > 4 and (year := ref[-4:]).isnumeric() and (ref[-5].isalpha() or ref[-5] in separators) and (author_len := width(author := check_ref(ref[:-4], reference_font, ref_maxW), reference_font)) > width(year, reference_font):
                # checking for a year in the reference name to print it on the second line
                ref = f'{author}\n{year}'
                ref_len = author_len
            else:
                ref = check_ref(ref, reference_font, ref_maxW)
                ref_len = width(ref, reference_font)
            draw.multiline_text(
                (center_x+end_dx, center_y-r_active-workaround_shift),
                ref, fill=text_color, font=reference_font,
                anchor=end_anchor, align=end_align, spacing=0,
            )

        if obj_name.index or obj_name.info:
            index = '\n'.join(filter(None, (obj_name.index, obj_name.info(lang))))
            index_font = _text_font(
                'extra_condensed_light', small_size, index,
            )
            if '+' in index:
                index = index.replace('+', '\n+')
            else:
                free_space = 2*r_active - ref_len - tiny_space
                try:
                    index = '\n'.join(line_splitter(index, index_font, free_space))
                except RecursionError:
                    # the case of wide reference name (on the first line)
                    index = '\n' + '\n'.join(line_splitter(index, index_font, r_active))
            draw.multiline_text(
                (center_x+start_dx, center_y-r_active-workaround_shift),
                f'{index}', fill=text_color, font=index_font,
                anchor=start_anchor, align=start_align, spacing=0,
            )

        if notes_flag and (note := obj_name.note(lang)):
            name += aux.superscript(notes.index(note) + 1)

        name_font = _text_font(
            'extra_condensed_regular', object_size, name,
        )
        split = line_splitter(name, name_font, 2*r_active)
        match len(split):
            case 1:
                shift = 0.5 * object_size
            case 4:
                shift = object_size + workaround_shift # not related, just works to move up the line a bit
            case _:
                shift = object_size
        if _is_rtl(name):
            draw.multiline_text(
                (center_x+r_active, center_y-shift), '\n'.join(split),
                fill=text_color, font=name_font, spacing=1,
                anchor='ra', align='right',
            )
        else:
            draw.multiline_text(
                (center_x-r_active, center_y-shift), '\n'.join(split),
                fill=text_color, font=name_font, spacing=1,
            )

    file_name = f'TCT_{strftime("%Y-%m-%d_%H-%M-%S")}_{aux.normalize_string(tag)}.{extension}'
    img.save(f'{folder}/{file_name}')
    print(f'Color table saved as {file_name}')

def fullness(width: int, total_width: int):
    """ Column determination criterion """
    remainder = width % total_width
    return remainder / total_width if remainder != 0 else 1

def generate_squircle(semiaxis: int, rounding_radius: float, factor: int = 10):
    """
    Generates antialiased squircle using the formula from
    https://math.stackexchange.com/questions/1649714/whats-the-equation-for-a-rectircle-perfect-rounded-corner-rectangle-without-s
    Antialiasing is achieved by scaling by the `factor` and then downsampling.
    """
    axis = 2 * semiaxis
    semiaxis_ = semiaxis * factor
    y, x = np.ogrid[-semiaxis_:semiaxis_, -semiaxis_:semiaxis_]
    exponent = axis / rounding_radius
    mask = np.abs(x+0.5)**exponent + np.abs(y+0.5)**exponent <= semiaxis_**exponent
    return mask.astype('float').reshape(axis, factor, axis, factor).mean(axis=(1,3)) # downsampled

def generate_squircle_contour(semiaxis: int, rounding_radius: float, width: int, factor: int = 10):
    """ Generates antialiased squircle contour """
    outer_squircle = generate_squircle(semiaxis, rounding_radius, factor)
    inner_squircle = generate_squircle(semiaxis-width, rounding_radius / semiaxis * (semiaxis - width), factor)
    reversed_width = 2 * semiaxis - width
    outer_squircle[width:reversed_width, width:reversed_width] -= inner_squircle
    return outer_squircle

separators = (' ', ':', '+', '-', '–', '—', '/')

def width(line: str, font: ImageFont.FreeTypeFont):
    """ Alias for measuring line width in pixels """
    return font.getlength(line)

def check_ref(ref: str, font: ImageFont.FreeTypeFont, maxW: float):
    """ Shortens the reference name if it exceeds the maximum width """
    ref = ref.strip()
    if len(ref) > 4 and (year := ref[-4:]).isnumeric() and (ref[-5].isalpha() or ref[-5] in separators):
        ref = ref[:-4].strip()
        maxW -= width(year, font)
    else:
        year = ''
    if width(ref, font) > maxW:
        while width(ref+'…', font) > maxW:
            ref = ref[:-1]
        ref = ref + '…'
    return ref + year

def line_splitter(line: str, font: ImageFont.FreeTypeFont, maxW: float) -> list[str]:
    """ Performs an adaptive line break at the specified width in pixels """
    if width(line, font) < maxW:
        return [line]
    else:
        return splitter_postprocessing(recursive_split(line.split(), font, maxW))

def combine_words(word0: str, word1: str):
    """ Joining or rejoining lines of text """
    if (last_symbol := word0[-1]) == word1[0] and last_symbol in separators:
        combination = f'{word0}{word1[1:]}'
    else:
        combination = f'{word0} {word1}'
    return combination

def get_numeric_end(word: str):
    """ Returns the number contained at the end of the string """
    number = ''
    for i in range(len(word), 0, -1):
        if word[i-1].isnumeric():
            number = word[i-1:]
        else:
            break
    return number

def recursive_split(lst: list, font: ImageFont.FreeTypeFont, maxW: float):
    """ A function that recursively splits and joins the list of strings to match `maxW` """
    words_widths = tuple(width(word, font) for word in lst)
    if len(lst) > 10:
        # Prevent recursion infinite loop, there can be no more than a few lines
        raise RecursionError(f'{lst} is unexpectedly long')
    if max(words_widths) > maxW:
        # Attempt to hyphenate the word
        for i in range(len(lst)):
            lst[i] = lst[i].strip()
            if width(lst[i], font) > maxW:
                # Check for a separator not on the edge
                for separator in separators:
                    if separator in (inner := lst[i][1:-1]):
                        part0, part1 = inner.split(separator, 1)
                        part1 += lst[i][-1]
                        lst[i] = f'{lst[i][0]}{part0}{separator}'.strip()
                        part1 = f'{separator}{part1}'.strip()
                        try:
                            lst[i+1] = combine_words(part1, lst[i+1])
                        except IndexError:
                            lst.append(part1)
                        recursive_split(lst, font, maxW)
                        break
                else:
                    # Moving a letter or a number per iteration
                    if (last_symbol := lst[i][-1]) in separators:
                        # don't hyphenate if already hyphenated
                        to_move = lst[i][-2]
                        lst[i] = lst[i][:-2] + last_symbol
                    elif (numeric_end := get_numeric_end(lst[i])) != '' and numeric_end != lst[i]:
                        # it's not good to split numbers, so attempt to get it all
                        to_move = numeric_end
                        lst[i] = lst[i][:-len(numeric_end)] + '-'
                    else:
                        # hyphenate the current line
                        to_move = last_symbol + ' '
                        lst[i] = lst[i][:-1] + '-'
                    try:
                        # adding to the next line
                        lst[i+1] = f'{to_move}{lst[i+1]}'
                    except IndexError:
                        # creating a new line
                        lst.append(to_move.strip())
                    lst = recursive_split(lst, font, maxW)
                break
    else:
        # Attempt to combine words
        for i in range(len(words_widths)-1):
            combination = combine_words(lst[i], lst[i+1])
            if width(combination, font) < maxW:
                lst[i] = combination
                lst.pop(i+1)
                lst = recursive_split(lst, font, maxW)
                break
    return lst

def splitter_postprocessing(lst: list):
    """ Removes hyphenation marks before footnotes """
    for i in range(1, len(lst)):
        if lst[i-1][-1] in separators and lst[i][0] in aux.superscript_digits:
            lst[i-1] = lst[i-1][:-1].strip()
    return lst
