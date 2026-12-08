"""Read-only selection of one or more canonical Notebook entries."""

from pathlib import Path

from lowkey_studies.notebook import NotebookEntry, query_entries, select_entry


def select_entries(
    notebook_root: Path,
    *,
    paths: tuple[Path, ...] = (),
    expressions: tuple[str, ...] = (),
) -> tuple[NotebookEntry, ...]:
    """Resolve explicit paths or filters, in deterministic canonical path order.

    Require exactly one selection mode; an empty selection is never an implicit
    request to select the entire Notebook. Duplicate paths are collapsed.
    """
    if bool(paths) == bool(expressions):
        raise ValueError("Specify either entry paths or metadata filters")
    if expressions:
        return query_entries(notebook_root, *expressions)
    entries: dict[Path, NotebookEntry] = {}
    for path in paths:
        entry = select_entry(notebook_root, path)
        entries[entry.path] = entry
    return tuple(sorted(entries.values(), key=lambda entry: entry.path.as_posix()))
