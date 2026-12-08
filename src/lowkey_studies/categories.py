"""Read-only category inventory derived from Notebook entries."""

from dataclasses import dataclass
from pathlib import Path
from typing import cast

from lowkey_studies.notebook import query_entries


@dataclass(frozen=True)
class CategoryCount:
    """Representative authored category spelling and number of entries."""

    name: str
    count: int


def list_categories(
    notebook_root: Path, *expressions: str
) -> tuple[CategoryCount, ...]:
    """Count each case-equivalent category once per matching entry."""
    counts: dict[str, int] = {}
    names: dict[str, str] = {}
    for entry in query_entries(notebook_root, *expressions):
        keys = [key for key in entry.metadata if key.casefold() == "categories"]
        if len(keys) > 1:
            raise ValueError(f"Ambiguous categories field in {entry.path}")
        if not keys:
            continue
        value = entry.metadata[keys[0]]
        items = cast(list[object], value) if isinstance(value, list) else [value]
        seen: set[str] = set()
        for item in items:
            if not isinstance(item, str) or not item.strip():
                continue
            key = item.casefold()
            if key in seen:
                continue
            seen.add(key)
            names.setdefault(key, item)
            counts[key] = counts.get(key, 0) + 1
    return tuple(CategoryCount(names[key], counts[key]) for key in sorted(counts))
