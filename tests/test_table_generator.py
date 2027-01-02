""" Tests for color-table layout and text fitting. """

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


def test_generate_table(tmp_path: Path):
    content = {
        ObjectName('Test object'): {
            'tags': ['featured'],
            'wavelength_nm': [500, 505, 510, 515],
            'spectral_dist': [1, 2, 3, 2],
            'is_albedo': True,
        }
    }
    generate_table(
        objectsDB=content,
        tag='featured',
        color_system=ac.ColorSystem('sRGB', 'Illuminant E'),
        gamma_correction=True,
        maximize_brightness=False,
        scale_factor=1,
        geom_albedo=True,
        sun_multiply=False,
        folder=str(tmp_path),
        extension='png',
        lang='en',
    )
    files = list(tmp_path.glob('TCT_*.png'))
    assert len(files) == 1
    assert files[0].stat().st_size > 0


def test_line_splitter_arabic():
    object_font = get_style_font(
        'extra_condensed_regular', 20, fallback=True,
    )
    line = 'نصف الكرة المتقدم'
    split = line_splitter(line, object_font, 80)
    assert len(split) > 1
    assert all(width(part, object_font) <= 80 for part in split)


def _record_table_fonts(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
    object_name: str,
    lang: str,
) -> list[tuple[FontStyle, bool]]:
    fallback_calls: list[tuple[FontStyle, bool]] = []
    original = tg.get_style_font

    def spy(
        style: FontStyle, size: int, *, fallback: bool = False,
    ) -> ImageFont.FreeTypeFont:
        fallback_calls.append((style, fallback))
        return original(style, size, fallback=fallback)

    monkeypatch.setattr(tg, 'get_style_font', spy)
    content = {
        ObjectName(object_name): {
            'tags': ['featured'],
            'wavelength_nm': [500, 505, 510, 515],
            'spectral_dist': [1, 2, 3, 2],
            'is_albedo': True,
        }
    }
    generate_table(
        objectsDB=content,
        tag='featured',
        color_system=ac.ColorSystem('sRGB', 'Illuminant E'),
        gamma_correction=True,
        maximize_brightness=False,
        scale_factor=1,
        geom_albedo=True,
        sun_multiply=False,
        folder=str(tmp_path),
        extension='png',
        lang=lang,
    )
    return fallback_calls


def test_generate_table_localized_text_uses_fallback(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch,
):
    calls = _record_table_fonts(tmp_path, monkeypatch, 'Test object', 'ar')
    assert any(style == 'normal_bold' and flag for style, flag in calls)
    assert any(style == 'condensed_bold' and flag for style, flag in calls)
    info_flags = {
        flag for style, flag in calls if style == 'condensed_regular'
    }
    assert info_flags == {True, False}


def test_generate_table_keeps_references_narrow(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch,
):
    calls = _record_table_fonts(
        tmp_path, monkeypatch, 'Earth: Synthetic spectrum | Ref2020', 'ar',
    )
    reference_flags = {
        flag for style, flag in calls if style == 'extra_condensed_light'
    }
    assert reference_flags == {False}
    assert any(
        style == 'extra_condensed_regular' and flag
        for style, flag in calls
    )


@pytest.mark.parametrize(
    ('lang', 'object_name', 'expected_fallback'),
    [
        ('en', 'Test object', False),
        ('en', 'שלום', True),
        ('ar', 'Test object', False),
    ],
)
def test_generate_table_selects_name_font_per_text(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
    lang: str,
    object_name: str,
    expected_fallback: bool,
):
    calls = _record_table_fonts(tmp_path, monkeypatch, object_name, lang)
    name_flags = {
        flag for style, flag in calls if style == 'extra_condensed_regular'
    }
    assert name_flags == {expected_fallback}


def test_generate_table_aligns_rtl_object_names(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch,
):
    drawn: dict[str, tuple[object, object]] = {}
    original = ImageDraw.ImageDraw.multiline_text

    def spy(self, xy, text, *args, **kwargs):
        drawn[text] = (kwargs.get('anchor'), kwargs.get('align'))
        return original(self, xy, text, *args, **kwargs)

    monkeypatch.setattr(ImageDraw.ImageDraw, 'multiline_text', spy)
    content = {
        ObjectName(name): {
            'tags': ['featured'],
            'wavelength_nm': [500, 505, 510, 515],
            'spectral_dist': [1, 2, 3, 2],
            'is_albedo': True,
        }
        for name in ('Earth', 'Test object', '61 Cygni A')
    }
    generate_table(
        objectsDB=content,
        tag='featured',
        color_system=ac.ColorSystem('sRGB', 'Illuminant E'),
        gamma_correction=True,
        maximize_brightness=False,
        scale_factor=1,
        geom_albedo=True,
        sun_multiply=False,
        folder=str(tmp_path),
        extension='png',
        lang='ar',
    )
    assert drawn['الأرض'] == ('ra', 'right')
    assert drawn['61 الدجاجة A'] == ('ra', 'right')
    assert drawn['Test object'] == (None, None)


def test_generate_table_orders_squares_by_language_direction(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch,
):
    original = ImageDraw.ImageDraw.multiline_text

    def capture(lang: str) -> dict[str, float]:
        positions: dict[str, float] = {}

        def spy(self, xy, text, *args, **kwargs):
            if str(text).startswith('Object '):
                positions[str(text)] = float(xy[0])
            return original(self, xy, text, *args, **kwargs)

        monkeypatch.setattr(ImageDraw.ImageDraw, 'multiline_text', spy)
        folder = tmp_path / lang
        folder.mkdir()
        content = {
            ObjectName(f'Object {index}'): {
                'tags': ['featured'],
                'wavelength_nm': [500, 505, 510, 515],
                'spectral_dist': [1, 2, 3, 2],
                'is_albedo': True,
            }
            for index in range(4)
        }
        generate_table(
            objectsDB=content,
            tag='featured',
            color_system=ac.ColorSystem('sRGB', 'Illuminant E'),
            gamma_correction=True,
            maximize_brightness=False,
            scale_factor=1,
            geom_albedo=True,
            sun_multiply=False,
            folder=str(folder),
            extension='png',
            lang=lang,
        )
        return positions

    rtl = capture('ar')
    assert rtl['Object 0'] == rtl['Object 3'] > rtl['Object 1'] > rtl['Object 2']
    ltr = capture('en')
    assert ltr['Object 0'] == ltr['Object 3'] < ltr['Object 1'] < ltr['Object 2']


def test_generate_table_aligns_notes_and_info_by_language_direction(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch,
):
    original = ImageDraw.ImageDraw.text

    def capture(lang: str) -> list[tuple[str, tuple[float, float], str | None]]:
        calls: list[tuple[str, tuple[float, float], str | None]] = []

        def spy(self, xy, text, *args, **kwargs):
            calls.append((str(text), (float(xy[0]), float(xy[1])), kwargs.get('anchor')))
            return original(self, xy, text, *args, **kwargs)

        monkeypatch.setattr(ImageDraw.ImageDraw, 'text', spy)
        folder = tmp_path / lang
        folder.mkdir()
        content = {
            ObjectName('Earth: Synthetic spectrum'): {
                'tags': ['featured'],
                'wavelength_nm': [500, 505, 510, 515],
                'spectral_dist': [1, 2, 3, 2],
                'is_albedo': True,
            },
            ObjectName('Amalthea: Trailing side'): {
                'tags': ['featured'],
                'wavelength_nm': [500, 505, 510, 515],
                'spectral_dist': [1, 2, 3, 2],
                'is_albedo': True,
            },
        }
        generate_table(
            objectsDB=content,
            tag='featured',
            color_system=ac.ColorSystem('sRGB', 'Illuminant E'),
            gamma_correction=True,
            maximize_brightness=False,
            scale_factor=1,
            geom_albedo=True,
            sun_multiply=False,
            folder=str(folder),
            extension='png',
            lang=lang,
        )
        return calls

    rtl = capture('ar')
    rtl_notes = next(pos for text, pos, _ in rtl if text == tr.table_notes['ar'])
    rtl_info = next(pos for text, pos, _ in rtl if text == tr.table_info['ar'])
    rtl_block = [anchor for _, _, anchor in rtl if anchor in ('la', 'ra')]
    assert rtl_block and all(anchor == 'ra' for anchor in rtl_block)
    assert rtl_notes[0] > rtl_info[0]

    ltr = capture('en')
    ltr_notes = next(pos for text, pos, _ in ltr if text == tr.table_notes['en'])
    ltr_info = next(pos for text, pos, _ in ltr if text == tr.table_info['en'])
    ltr_block = [anchor for _, _, anchor in ltr if anchor in ('la', 'ra')]
    assert ltr_block and all(anchor == 'la' for anchor in ltr_block)
    assert ltr_notes[0] < ltr_info[0]


def test_generate_table_mirrors_cell_corners_for_rtl(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch,
):
    text_calls: list[tuple[str, object, str | None]] = []
    multiline_calls: list[tuple[str, object, str | None, str | None]] = []
    original_text = ImageDraw.ImageDraw.text
    original_multiline = ImageDraw.ImageDraw.multiline_text

    def spy_text(self, xy, text, *args, **kwargs):
        text_calls.append((str(text), xy, kwargs.get('anchor')))
        return original_text(self, xy, text, *args, **kwargs)

    def spy_multiline(self, xy, text, *args, **kwargs):
        multiline_calls.append((
            str(text), xy, kwargs.get('anchor'), kwargs.get('align'),
        ))
        return original_multiline(self, xy, text, *args, **kwargs)

    monkeypatch.setattr(ImageDraw.ImageDraw, 'text', spy_text)
    monkeypatch.setattr(
        ImageDraw.ImageDraw, 'multiline_text', spy_multiline,
    )

    def run(lang: str) -> tuple[float, float]:
        text_calls.clear()
        multiline_calls.clear()
        folder = tmp_path / lang
        folder.mkdir()
        content = {
            ObjectName('(123) Test object (B1 V) | Author2020'): {
                'tags': ['featured'],
                'wavelength_nm': [500, 505, 510, 515],
                'spectral_dist': [1, 2, 3, 2],
            }
        }
        generate_table(
            objectsDB=content,
            tag='featured',
            color_system=ac.ColorSystem('sRGB', 'Illuminant E'),
            gamma_correction=True,
            maximize_brightness=False,
            scale_factor=1,
            geom_albedo=True,
            sun_multiply=False,
            folder=str(folder),
            extension='png',
            lang=lang,
        )
        ref_call = next(c for c in multiline_calls if 'Author' in c[0])
        index_call = next(c for c in multiline_calls if 'B1 V' in c[0])
        note_call = next(
            c for c in text_calls if c[0] == tr.table_no_albedo[lang]
        )
        assert ref_call[2] == ('la' if lang == 'ar' else 'ra')
        assert index_call[2] == ('ra' if lang == 'ar' else 'la')
        assert note_call[2] == ('ls' if lang == 'ar' else 'rs')
        return float(ref_call[1][0]), float(index_call[1][0])  # type: ignore[index]

    ar_ref_x, ar_index_x = run('ar')
    en_ref_x, en_index_x = run('en')
    assert ar_index_x > ar_ref_x
    assert en_index_x < en_ref_x


def test_generate_table_with_unknown_filter(tmp_path: Path, capsys):
    content = {
        ObjectName('Broken filter object'): {
            'tags': ['featured'],
            'filters': ['No/Such.Filter'],
            'spectral_dist': [1],
        }
    }
    generate_table(
        objectsDB=content,
        tag='featured',
        color_system=ac.ColorSystem('sRGB', 'Illuminant E'),
        gamma_correction=True,
        maximize_brightness=False,
        scale_factor=1,
        geom_albedo=True,
        sun_multiply=False,
        folder=str(tmp_path),
        extension='png',
        lang='en',
    )
    files = list(tmp_path.glob('TCT_*.png'))
    assert len(files) == 1
    assert files[0].stat().st_size > 0
    output = capsys.readouterr().out
    assert 'Broken filter object' in output
    assert 'No/Such.Filter' in output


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
