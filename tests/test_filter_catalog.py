""" Tests for the local filter catalog helpers. """

import json
from pathlib import Path

from astrocolor.config import Config

from truecolortools.filter_catalog import (
    FILTER_CATALOG_CACHE_FILENAME,
    SERVER_STATUS_TTL_SECONDS,
    build_local_catalog,
    compose_filter_id,
    server_is_recently_reachable,
)


def test_compose_filter_id():
    assert compose_filter_id('Generic', 'Bessell', 'V') == 'Generic/Bessell.V'
    assert compose_filter_id('Generic', 'Bessell', '') == ''
    assert compose_filter_id('', '', '') == ''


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
