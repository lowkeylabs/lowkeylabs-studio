"""Explicit application of a whole-folder relocation plan."""

from pathlib import Path

from lowkey_studies.discovery import checked_directory
from lowkey_studies.move_plan import MovePlan, plan_relocation


def apply_move(notebook_root: Path, plan: MovePlan) -> Path:
    """Revalidate and rename the folder; return its Notebook-relative path.

    No copy/delete fallback, metadata edits, or implicit directory creation.
    Callers must avoid concurrent filesystem changes during application.
    """
    root = checked_directory(notebook_root)
    current = plan_relocation(root, plan.source, plan.destination)
    if current != plan:
        raise ValueError("Relocation plan no longer matches canonical paths")
    (root / current.source).rename(root / current.destination)
    return current.destination
