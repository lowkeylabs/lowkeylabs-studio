"""Resolve Notebook CLI selections independently of the requested action."""

from pathlib import Path

from lowkey_studies.discovery import NOTEBOOK_ROOT
from lowkey_studies.notebook import NotebookEntry, query_entries
from lowkey_studies.numeric_selection import select_ids
from lowkey_studies.selection import select_entries


def resolve_selection(
    repository_root: Path,
    *,
    ids: str | None = None,
    entry: Path | None = None,
    expressions: tuple[str, ...] = (),
) -> tuple[NotebookEntry, ...]:
    """Resolve one selection mode; absent selectors mean the whole Notebook."""
    if sum((ids is not None, entry is not None, bool(expressions))) > 1:
        raise ValueError("Specify only one Notebook selection mode")
    if ids is not None:
        return select_ids(repository_root, ids)
    root = repository_root / NOTEBOOK_ROOT
    if entry is not None:
        return select_entries(root, paths=(entry,))
    return query_entries(root, *expressions)
