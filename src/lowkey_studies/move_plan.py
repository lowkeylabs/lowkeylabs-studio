"""Read-only plans for whole-folder Notebook relocation."""

from dataclasses import dataclass
from pathlib import Path

from lowkey_studies.discovery import checked_directory
from lowkey_studies.notebook import select_entry


@dataclass(frozen=True)
class MovePlan:
    """Source and destination directories relative to the Notebook root."""

    source: Path
    destination: Path


def plan_relocation(
    notebook_root: Path, selection: Path, destination: Path
) -> MovePlan:
    root = checked_directory(notebook_root)
    source = select_entry(root, selection).path
    if destination.is_absolute() or not destination.parts or ".." in destination.parts:
        raise ValueError(f"Expected a Notebook-relative destination: {destination}")
    if destination == source:
        raise ValueError("Source and destination are the same")
    if destination.is_relative_to(source):
        raise ValueError("Cannot move an entry into its own descendants")
    parent = checked_directory(root / destination.parent)
    if not parent.is_relative_to(root):
        raise ValueError(f"Outside Notebook: {parent}")
    target = parent / destination.name
    if target.is_symlink() or target.exists():
        raise FileExistsError(f"Destination already exists: {target}")
    return MovePlan(source, target.relative_to(root))


def plan_move(notebook_root: Path, selection: Path, parent: Path) -> MovePlan:
    """Plan relocation into an existing directory, retaining the folder name."""
    return plan_relocation(notebook_root, selection, parent / selection.name)


def plan_rename(notebook_root: Path, selection: Path, name: str) -> MovePlan:
    """Plan a literal folder rename within the current parent directory."""
    if not name.strip() or name in (".", "..") or "/" in name or "\\" in name:
        raise ValueError(f"Expected a single folder name: {name}")
    return plan_relocation(notebook_root, selection, selection.parent / name)
