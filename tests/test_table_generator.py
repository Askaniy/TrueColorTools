""" Tests for color-table generation, layout, and text fitting. """

from contextlib import redirect_stdout
from io import StringIO
from pathlib import Path

import astrocolor as ac
import pytest
from PIL import ImageDraw, ImageFont

import truecolortools.database as db
import truecolortools.strings as tr
import truecolortools.table_generator as tg
from truecolortools.database import ObjectName
from truecolortools.font_loader import FontStyle, get_font, get_style_font
from truecolortools.table_generator import generate_table, line_splitter, width

COLOR_SYSTEM = ac.ColorSystem('sRGB', 'Illuminant E')


def _entry(**overrides) -> dict:
    data = {
        'tags': ['featured'],
        'wavelength_nm': [500, 505, 510, 515],
        'spectral_dist': [1, 2, 3, 2],
        'is_albedo': True,
    }
    data.update(overrides)
    return data


def _generate_table(
    folder: Path,
    content: dict,
    *,
    lang: str = 'en',
) -> None:
    generate_table(
        objectsDB=content,
        tag='featured',
        color_system=COLOR_SYSTEM,
        gamma_correction=True,
        maximize_brightness=False,
        scale_factor=1,
        geom_albedo=True,
        sun_multiply=False,
        folder=str(folder),
        extension='png',
        lang=lang,
    )


def _process(obj_name: ObjectName, content: dict):
    return tg._process_object(
        obj_name,
        content,
        COLOR_SYSTEM,
        gamma_correction=True,
        maximize_brightness=False,
        scale_factor=1,
        geom_albedo=True,
        sun_multiply=False,
    )


def _table_content() -> dict[ObjectName, dict]:
    content = {
        ObjectName('Broken object'): _entry(
            wavelength_nm=[500, 505], spectral_dist=[1],
        ),
        ObjectName('Earth: Synthetic spectrum'): _entry(),
        ObjectName('(123) Test object (B1 V) | Author2020'): {
            'tags': ['featured'],
            'wavelength_nm': [500, 505, 510, 515],
            'spectral_dist': [1, 2, 3, 2],
        },
        ObjectName('Test object'): _entry(),
        ObjectName('الأرض'): _entry(),
        ObjectName('61 Cygni A'): _entry(),
    }
    content.update({
        ObjectName(f'Object {index}'): _entry()
        for index in range(4)
    })
    return content


def _render_table(folder: Path, lang: str) -> dict:
    """ Renders one table and records its drawing calls and console output. """
    font_calls: list[tuple[FontStyle, bool]] = []
    text_calls: list[tuple[str, tuple[float, float], str | None]] = []
    multiline_calls: list[
        tuple[str, tuple[float, float], str | None, str | None, str | None]
    ] = []

    original_style = tg.get_style_font
    original_text = ImageDraw.ImageDraw.text
    original_multiline = ImageDraw.ImageDraw.multiline_text

    def style_spy(
        style: FontStyle, size: int, *, fallback: bool = False,
    ) -> ImageFont.FreeTypeFont:
        font_calls.append((style, fallback))
        return original_style(style, size, fallback=fallback)

    def text_spy(self, xy, text, *args, **kwargs):
        text_calls.append((
            str(text), (float(xy[0]), float(xy[1])), kwargs.get('anchor'),
        ))
        return original_text(self, xy, text, *args, **kwargs)

    def multiline_spy(self, xy, text, *args, **kwargs):
        font = kwargs.get('font')
        font_file = Path(str(font.path)).name if font is not None else None
        multiline_calls.append((
            str(text),
            (float(xy[0]), float(xy[1])),
            kwargs.get('anchor'),
            kwargs.get('align'),
            font_file,
        ))
        return original_multiline(self, xy, text, *args, **kwargs)

    output = StringIO()
    with pytest.MonkeyPatch.context() as monkeypatch:
        monkeypatch.setattr(tg, 'get_style_font', style_spy)
        monkeypatch.setattr(ImageDraw.ImageDraw, 'text', text_spy)
        monkeypatch.setattr(
            ImageDraw.ImageDraw, 'multiline_text', multiline_spy,
        )
        with redirect_stdout(output):
            _generate_table(folder, _table_content(), lang=lang)
    return {
        'folder': folder,
        'fonts': font_calls,
        'texts': text_calls,
        'multilines': multiline_calls,
        'output': output.getvalue(),
    }


@pytest.fixture(scope='module')
def rendered_tables(tmp_path_factory: pytest.TempPathFactory):
    """ Renders the shared ar/en tables once and records drawing calls. """
    root = tmp_path_factory.mktemp('tables')
    records = {}
    for lang in ('ar', 'en'):
        folder = root / lang
        folder.mkdir()
        records[lang] = _render_table(folder, lang)
    return records


def test_line_splitter():
    object_font = get_font('FiraSansExtraCondensed-Regular.ttf', 20)
    assert line_splitter('Sun', object_font, 114) == ['Sun']
    assert line_splitter('2MASSW J0746425+200032', object_font, 114) == ['2MASSW', 'J0746425+', '+200032']
    assert line_splitter('Rings of Uranus', object_font, 114) == ['Rings of', 'Uranus']
    assert line_splitter('Gǃkúnǁʼhòmdímà', object_font, 114) == ['Gǃkúnǁʼhòmdí-', 'mà']
    assert line_splitter('Honda–Mrkos–Pajdušáková', object_font, 114) == ['Honda–', '–Mrkos–', '–Pajdušáková']
    assert line_splitter('Churyumov–Gerasimenko', object_font, 114) == ['Churyumov–', '–Gerasimenko']
    assert line_splitter('Churyumov–Gerasimenko³⁰', object_font, 114) == ['Churyumov–', '–Gerasimenk-', 'o³⁰']
    assert line_splitter('Чурюмова — Герасименко³⁰', object_font, 114) == ['Чурюмова —', 'Герасименко', '³⁰']
    assert line_splitter('Tschurjumow-Gerassimenko³⁰', object_font, 114) == ['Tschurjumow-', '-Gerassimenk-', 'o³⁰']
    assert line_splitter('Бернардинелли — Бернштейна', object_font, 114) == ['Бернардинел-', 'ли —', 'Бернштейна']
    assert line_splitter('136472', object_font, 32) == ['136-', '472']


def test_line_splitter_arabic():
    object_font = get_style_font(
        'extra_condensed_regular', 20, fallback=True,
    )
    line = 'نصف الكرة المتقدم'
    split = line_splitter(line, object_font, 80)
    assert len(split) > 1
    assert all(width(part, object_font) <= 80 for part in split)


def test_generate_table_saves_png(rendered_tables):
    for record in rendered_tables.values():
        files = list(record['folder'].glob('TCT_*.png'))
        assert len(files) == 1
        assert files[0].stat().st_size > 0


def test_generate_table_continues_after_object_error(rendered_tables):
    for record in rendered_tables.values():
        assert 'Broken object: InconsistentAxesError:' in record['output']
        assert record['output'].count('InconsistentAxesError') == 1


def test_generate_table_localized_text_uses_fallback(rendered_tables):
    calls = rendered_tables['ar']['fonts']
    assert any(style == 'normal_bold' and flag for style, flag in calls)
    assert any(style == 'condensed_bold' and flag for style, flag in calls)
    info_flags = {
        flag for style, flag in calls if style == 'condensed_regular'
    }
    assert info_flags == {True, False}


def test_generate_table_keeps_references_narrow(rendered_tables):
    for record in rendered_tables.values():
        ref_call = next(c for c in record['multilines'] if 'Author' in c[0])
        assert ref_call[4] == 'FiraSansExtraCondensed-Light.ttf'


def test_generate_table_selects_name_font_per_text(rendered_tables):
    for record in rendered_tables.values():
        name_flags = {
            flag for style, flag in record['fonts']
            if style == 'extra_condensed_regular'
        }
        assert name_flags == {False, True}


def test_generate_table_aligns_rtl_object_names(rendered_tables):
    drawn = {
        text: (anchor, align)
        for text, _, anchor, align, _ in rendered_tables['ar']['multilines']
    }
    assert drawn['الأرض'] == ('ra', 'right')
    assert drawn['61 الدجاجة A'] == ('ra', 'right')
    assert drawn['Test object'] == (None, None)


def test_generate_table_orders_squares_by_language_direction(rendered_tables):
    positions = {
        lang: {
            text: xy[0]
            for text, xy, _anchor in record['texts']
            if text.startswith('Object ')
        }
        for lang, record in rendered_tables.items()
    }
    assert set(positions['en']) == {f'Object {index}' for index in range(4)}
    assert (
        positions['en']['Object 0'] < positions['en']['Object 1']
        < positions['en']['Object 2'] < positions['en']['Object 3']
    )
    assert (
        positions['ar']['Object 0'] > positions['ar']['Object 1']
        > positions['ar']['Object 2'] > positions['ar']['Object 3']
    )
    mirror_sum = positions['ar']['Object 0'] + positions['en']['Object 0']
    for name in positions['en']:
        assert positions['ar'][name] + positions['en'][name] == pytest.approx(
            mirror_sum
        )


def test_generate_table_aligns_notes_and_info_by_language_direction(
    rendered_tables,
):
    for lang, expected_anchor in (('ar', 'ra'), ('en', 'la')):
        calls = rendered_tables[lang]['texts']
        notes_x = next(
            xy[0] for text, xy, _ in calls if text == tr.table_notes[lang]
        )
        info_x = next(
            xy[0] for text, xy, _ in calls if text == tr.table_info[lang]
        )
        block = [
            anchor for _, _, anchor in calls if anchor in ('la', 'ra')
        ]
        assert block and all(anchor == expected_anchor for anchor in block)
        assert (notes_x > info_x) if lang == 'ar' else (notes_x < info_x)


def test_generate_table_mirrors_cell_corners_for_rtl(rendered_tables):
    corners = {}
    for lang, record in rendered_tables.items():
        ref_call = next(c for c in record['multilines'] if 'Author' in c[0])
        index_call = next(c for c in record['multilines'] if 'B1 V' in c[0])
        note_call = next(
            c for c in record['texts'] if c[0] == tr.table_no_albedo[lang]
        )
        assert ref_call[2] == ('la' if lang == 'ar' else 'ra')
        assert index_call[2] == ('ra' if lang == 'ar' else 'la')
        assert note_call[2] == ('ls' if lang == 'ar' else 'rs')
        corners[lang] = (ref_call[1][0], index_call[1][0])
    ar_ref_x, ar_index_x = corners['ar']
    en_ref_x, en_index_x = corners['en']
    assert ar_index_x > ar_ref_x
    assert en_index_x < en_ref_x


def test_generate_table_with_unknown_filter(
    tmp_path: Path, capsys: pytest.CaptureFixture[str],
):
    content = {
        ObjectName('Broken filter object'): {
            'tags': ['featured'],
            'filters': ['No/Such.Filter'],
            'spectral_dist': [1],
        }
    }
    with ac.Config.override(allow_internet_access=False):
        _generate_table(tmp_path, content)
    files = list(tmp_path.glob('TCT_*.png'))
    assert len(files) == 1
    assert files[0].stat().st_size > 0
    output = capsys.readouterr().out
    assert 'Broken filter object' in output
    assert 'No/Such.Filter' in output


def test_process_object_prints_compact_warnings(
    capsys: pytest.CaptureFixture[str],
):
    obj_name = ObjectName('(1) Test object | Ref2020')
    content = _entry(
        wavelength_nm=[510, 500, 500, 505, 515],
        spectral_dist=[2, 1, 2, 3, 2],
        uncertainty=[0.1, float('nan'), 0.1, 0.1, 0.1],
    )
    body, color_array, _estimated = _process(obj_name, content)
    assert body is not None
    assert color_array is not None
    captured = capsys.readouterr()
    lines = captured.out.splitlines()
    assert len(lines) == 1
    prefix, categories = lines[0].split(': ', 1)
    assert prefix == str(obj_name)
    assert sorted(categories.split(', ')) == [
        'NonFiniteValuesWarning', 'SpectralAxisWarning',
    ]
    for text in (
        'Duplicate wavelengths detected',
        'Wavelengths are not strictly increasing',
        'Non-finite values detected',
        'LowOverlapWarning',
    ):
        assert text not in captured.out
    assert captured.err == ''


def test_process_object_prints_error(capsys: pytest.CaptureFixture[str]):
    obj_name = ObjectName('Broken object')
    content = _entry(wavelength_nm=[500, 505], spectral_dist=[1])
    body, color_array, estimated = _process(obj_name, content)
    assert body is None
    assert color_array is None
    assert estimated is None
    captured = capsys.readouterr()
    assert captured.out == (
        f'{obj_name}: InconsistentAxesError: '
        'The spectral axis size does not match the spectral distribution '
        'size (2 vs 1) for "Broken object".\n'
    )
    assert captured.err == ''


def test_database_import(tmp_path: Path):
    file = tmp_path / 'db.json5'
    file.write_text(
        """
        {
            'Ref': ['Source', 'https://example.org'],
            'Object': {tags: ['featured', 'group/sub'], spectral_dist: [1], wavelength_nm: [500]},
        }
        """,
        encoding='UTF-8',
    )
    objects, references = db.import_folder(str(tmp_path))
    assert len(objects) == 1
    assert 'Ref' in references
    assert db.tag_list(objects) == ['ALL', 'featured', 'group', 'group/sub']
