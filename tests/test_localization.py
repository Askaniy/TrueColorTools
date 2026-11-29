""" Tests for localization completeness and language documentation. """

import ast
from collections.abc import Iterator
from pathlib import Path

import pytest

import truecolortools.strings as tr

REPO_ROOT = Path(__file__).resolve().parents[1]
PACKAGE_DIR = REPO_ROOT / 'src' / 'truecolortools'
README_PATH = REPO_ROOT / 'README.md'

# English names used in the README. A new language needs an entry here and a
# mention in the "Multilingual support" line of README.md.
README_LANGUAGE_NAMES = {
    'en': 'English',
    'ru': 'Russian',
    'de': 'German',
    'ar': 'Arabic',
}


def _language_dicts() -> Iterator[tuple[str, dict[str, object]]]:
    """Yield translation dictionaries, which are keyed by language code."""
    for name, value in vars(tr).items():
        if isinstance(value, dict) and 'en' in value:
            yield name, value


def _is_empty(value: object) -> bool:
    if isinstance(value, str):
        return not value.strip()
    if isinstance(value, (list, tuple)):
        return not value
    return not value


def test_language_dicts_have_all_codes():
    codes = tuple(tr.langs.values())
    incomplete = {}
    for name, translations in _language_dicts():
        missing = [code for code in codes if code not in translations]
        if missing:
            incomplete[name] = missing

    assert not incomplete, f'Translation dictionaries are missing language codes: {incomplete}'


def test_language_sequences_have_equal_lengths():
    codes = tuple(tr.langs.values())
    mismatches = {}

    for name, translations in _language_dicts():
        lengths = {}
        non_sequences = []
        for code in codes:
            if code not in translations:
                continue
            value = translations[code]
            if isinstance(value, (list, tuple)):
                lengths[code] = len(value)
            else:
                non_sequences.append(code)

        if not lengths:
            continue
        if non_sequences or len(set(lengths.values())) > 1:
            mismatches[name] = {
                'non_sequences': non_sequences,
                'lengths': lengths,
            }

    assert not mismatches, f'Localized sequences have inconsistent types or lengths: {mismatches}'


def test_nonempty_translations_are_not_empty():
    codes = tuple(tr.langs.values())
    empty = {}

    for name, translations in _language_dicts():
        if _is_empty(translations.get('en')):
            continue

        missing_or_empty = [
            code
            for code in codes
            if code not in translations or _is_empty(translations[code])
        ]
        if missing_or_empty:
            empty[name] = missing_or_empty

    assert not empty, f'Non-empty English strings have empty translations: {empty}'


@pytest.mark.parametrize(
    ('code', 'language'),
    [('ar', 'Arabic'), ('ru', 'Russian')],
)
def test_names_and_notes_have_arabic_and_russian_translations(code: str, language: str):
    codes = tuple(tr.langs.values())
    assert code in codes, f'{language} is missing from langs'

    missing = {}
    for attribute in ('names', 'notes'):
        translations = getattr(tr, attribute)
        missing[attribute] = [
            key
            for key, value in translations.items()
            if key and value and code not in value
        ]

    problems = {attribute: keys for attribute, keys in missing.items() if keys}
    assert not problems, f'Object names or notes are missing {language} translations: {problems}'


def _strings_aliases(tree: ast.AST) -> set[str]:
    """Return local names that refer to the truecolortools.strings module."""
    aliases = set()
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for alias in node.names:
                if alias.name == 'truecolortools.strings':
                    aliases.add(alias.asname or 'truecolortools')
        elif isinstance(node, ast.ImportFrom) and node.module == 'truecolortools':
            for alias in node.names:
                if alias.name == 'strings':
                    aliases.add(alias.asname or 'strings')
    return aliases


def _used_translation_attributes() -> dict[str, list[str]]:
    used = {}
    for path in sorted(PACKAGE_DIR.rglob('*.py')):
        tree = ast.parse(path.read_text(encoding='utf-8'), filename=str(path))
        aliases = _strings_aliases(tree)
        if not aliases:
            continue

        attributes = {
            node.attr
            for node in ast.walk(tree)
            if isinstance(node, ast.Attribute)
            and isinstance(node.value, ast.Name)
            and node.value.id in aliases
        }
        used[str(path.relative_to(REPO_ROOT))] = sorted(attributes)
    return used


def test_used_translation_attributes_exist():
    used = _used_translation_attributes()
    assert used, 'No modules importing truecolortools.strings as tr were found'

    missing = {
        path: [attribute for attribute in attributes if not hasattr(tr, attribute)]
        for path, attributes in used.items()
    }
    problems = {path: attributes for path, attributes in missing.items() if attributes}
    assert not problems, f'Code uses translation attributes that do not exist: {problems}'


def test_langs_codes_are_nonempty_and_unique():
    codes = list(tr.langs.values())
    assert codes, 'langs must contain at least one language'
    assert all(isinstance(code, str) and code.strip() for code in codes), (
        f'Language codes must be non-empty strings: {codes!r}'
    )
    assert len(codes) == len(set(codes)), f'Language codes must be unique: {codes!r}'


def test_readme_mentions_every_language():
    codes = list(tr.langs.values())
    unknown_codes = [code for code in codes if code not in README_LANGUAGE_NAMES]
    assert not unknown_codes, (
        f'Language codes {unknown_codes} are missing from README_LANGUAGE_NAMES. '
        'Add their English names here and mention them in README.md.'
    )

    readme_lines = README_PATH.read_text(encoding='utf-8').splitlines()
    support_lines = []
    for line in readme_lines:
        stripped = line.strip()
        if stripped.startswith(('- ', '* ')):
            stripped = stripped[2:].strip()
        if stripped.startswith('Multilingual support:'):
            support_lines.append(stripped)

    assert support_lines, 'README.md must contain a line starting with "Multilingual support:"'

    missing_names = [
        README_LANGUAGE_NAMES[code]
        for code in codes
        if not any(README_LANGUAGE_NAMES[code] in line for line in support_lines)
    ]
    assert not missing_names, (
        'README.md "Multilingual support" line is missing languages: '
        f'{missing_names}. Update README.md and README_LANGUAGE_NAMES together.'
    )
