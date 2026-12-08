"""Resolve one-based numeric selectors against the last saved listing."""

import re
from pathlib import Path

from lowkey_studies.discovery import NOTEBOOK_ROOT
from lowkey_studies.listing_cache import load_listing
from lowkey_studies.notebook import NotebookEntry
from lowkey_studies.selection import select_entries

_TOKEN = re.compile(r"([1-9][0-9]*)(?:-([1-9][0-9]*))?")


def parse_ids(expression: str, count: int) -> tuple[int, ...]:
    """Parse inclusive ranges and individual IDs, deduplicated and sorted."""
    ids: set[int] = set()
    for token in expression.split(","):
        match = _TOKEN.fullmatch(token)
        if match is None:
            raise ValueError(f"Invalid numeric selector: {token!r}")
        first = int(match.group(1))
        last = int(match.group(2) or match.group(1))
        if first > last or last > count:
            raise ValueError(f"Invalid ID range for listing of {count}: {token}")
        ids.update(range(first, last + 1))
    return tuple(sorted(ids))


def select_ids(repository_root: Path, expression: str) -> tuple[NotebookEntry, ...]:
    """Resolve cached paths without rediscovery or renumbering."""
    listing = load_listing(repository_root)
    if listing is None:
        raise ValueError("No saved listing; run lks to list entries first")
    ids = parse_ids(expression, len(listing))
    paths = tuple(listing[number - 1] for number in ids)
    try:
        return select_entries(repository_root / NOTEBOOK_ROOT, paths=paths)
    except (OSError, ValueError) as error:
        raise ValueError(f"Stale or invalid listing; run lks again: {error}") from error
