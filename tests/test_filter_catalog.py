""" Tests for the local filter catalog helpers. """

import json
from pathlib import Path

from astrocolor.config import Config

from truecolortools.filter_catalog import (
    FILTER_CATALOG_CACHE_FILENAME,
    SERVER_STATUS_TTL_SECONDS,
    build_local_catalog,
    catalog_filter_ids,
    compose_filter_id,
    is_filter_id_prefix,
    is_numeric_filter_id,
    server_is_recently_reachable,
)


def test_compose_filter_id():
    assert compose_filter_id('Generic', 'Bessell', 'V') == 'Generic/Bessell.V'
    assert compose_filter_id('Generic', 'Bessell', '') == ''
    assert compose_filter_id('', '', '') == ''


def test_catalog_filter_ids_and_prefixes():
    catalog = {
        'Generic': {'Bessell': ('V', 'B')},
        'HST': {'ACS': ('F606W',)},
    }
    ids = catalog_filter_ids(catalog)
    assert ids == ('Generic/Bessell.B', 'Generic/Bessell.V', 'HST/ACS.F606W')
    assert is_filter_id_prefix('', ids)
    assert is_filter_id_prefix('Generic/Bess', ids)
    assert is_filter_id_prefix('Generic/Bessell.V', ids)
    assert not is_filter_id_prefix('Generic/Bessell.X', ids)


def test_numeric_filter_ids():
    assert is_numeric_filter_id('550')
    assert is_numeric_filter_id('550.5')
    assert is_numeric_filter_id('.5')
    assert not is_numeric_filter_id('')
    assert not is_numeric_filter_id('550 nm')


def test_local_catalog_contains_bundled_filters():
    catalog = build_local_catalog()
    assert 'Generic' in catalog
    assert 'Bessell' in catalog['Generic']
    assert 'V' in catalog['Generic']['Bessell']


def _write_status_cache(cached: Path, data: dict[str, object]) -> None:
    _ = (cached / FILTER_CATALOG_CACHE_FILENAME).write_text(
        json.dumps(data), encoding='utf-8'
    )


def test_svo_status_is_fresh_within_24_hours(tmp_path: Path):
    cached = tmp_path / 'cached'
    cached.mkdir()
    checked_at = 1_000_000.0
    _write_status_cache(cached, {'checked_at': checked_at, 'last_update': '2026-11-15'})
    with Config.override(cached_filters_folder=cached):
        assert server_is_recently_reachable(now=checked_at + SERVER_STATUS_TTL_SECONDS - 1)
        assert not server_is_recently_reachable(now=checked_at + SERVER_STATUS_TTL_SECONDS)
        assert not server_is_recently_reachable(now=checked_at - 1)


def test_svo_status_requires_successful_cache(tmp_path: Path):
    cached = tmp_path / 'cached'
    cached.mkdir()
    with Config.override(cached_filters_folder=cached):
        assert not server_is_recently_reachable(now=1_000_000.0)
    _write_status_cache(cached, {'checked_at': 1_000_000.0})
    with Config.override(cached_filters_folder=cached):
        assert not server_is_recently_reachable(now=1_000_000.0)
