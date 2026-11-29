"""
Helpers for browsing the AstroColor filter catalog
and composing filter IDs.
"""

import json
import re
from bisect import bisect_left
from collections.abc import Sequence
from time import time

import astrocolor as ac

from truecolortools.core import configure_filter_paths

type FilterCatalog = dict[str, dict[str, tuple[str, ...]]]

_NUMERIC_FILTER_PATTERN = re.compile(r'(?:\d+(?:\.\d*)?|\.\d+)')

# Importing `core` already configures the local folders; call again so this
# module is also safe to import on its own. The call is idempotent.
configure_filter_paths()

FILTER_CATALOG_CACHE_FILENAME = 'filter_catalog.json'
SERVER_STATUS_TTL_SECONDS = 24 * 60 * 60


def build_local_catalog() -> FilterCatalog:
    """
    Returns the facilities, instruments and bands available without network access.

    The catalog is a nested mapping ``facility -> instrument -> bands``. It is
    intentionally loaded with Internet access disabled so that opening the
    Filter catalog tab never waits for an SVO FPS timeout. The full, merged
    catalog can then be requested in the background.
    """
    with ac.Config.override(allow_internet_access=False):
        facilities = ac.get_facilities()
        catalog: FilterCatalog = {}
        for facility in facilities:
            instruments = ac.get_instruments(facility)
            catalog[facility] = {
                instrument: tuple(ac.get_bands(facility, instrument))
                for instrument in instruments
            }
    return catalog


def compose_filter_id(facility: str = '', instrument: str = '', band: str = '') -> str:
    """
    Composes the SVO FPS filter ID from its three catalog components.

    Returns an empty string until all three components are selected.
    """
    if facility and instrument and band:
        return f'{facility}/{instrument}.{band}'
    return ''


def catalog_filter_ids(catalog: FilterCatalog) -> tuple[str, ...]:
    """ Returns all complete filter IDs of a catalog, sorted for prefix lookup. """
    return tuple(sorted({
        compose_filter_id(facility, instrument, band)
        for facility, instruments in catalog.items()
        for instrument, bands in instruments.items()
        for band in bands
        if facility and instrument and band
    }))


def is_filter_id_prefix(value: str, filter_ids: Sequence[str]) -> bool:
    """
    Checks whether `value` can still become one of the known filter IDs.

    The IDs must be sorted, which `catalog_filter_ids()` guarantees. Binary
    search makes this cheap enough to run on every keystroke without touching
    the network or rescanning the filter folders.
    """
    if not value:
        return True
    index = bisect_left(filter_ids, value)
    return index < len(filter_ids) and filter_ids[index].startswith(value)


def is_numeric_filter_id(value: str) -> bool:
    """ Checks the TCT extension that accepts a wavelength in nm as a filter. """
    return bool(_NUMERIC_FILTER_PATTERN.fullmatch(value.strip()))


def server_is_recently_reachable(now: float | None = None) -> bool:
    """
    Checks whether SVO FPS was contacted successfully within the last 24 hours.

    AstroColor stores the successful "Last update" check as ``checked_at`` in
    its persistent catalog cache. A missing, stale or malformed cache means
    that the service is considered offline.
    """
    path = ac.Config.get_cached_filters_folder() / FILTER_CATALOG_CACHE_FILENAME
    try:
        raw = json.loads(path.read_text(encoding='utf-8'))
    except (OSError, ValueError):
        return False
    if not isinstance(raw, dict):
        return False

    checked_at = raw.get('checked_at')
    last_update = raw.get('last_update')
    if not isinstance(checked_at, (int, float)) or isinstance(checked_at, bool):
        return False
    if not isinstance(last_update, str) or not last_update:
        return False

    current = time() if now is None else now
    age = current - float(checked_at)
    return 0 <= age < SERVER_STATUS_TTL_SECONDS
