"""Read-only planning for moving multiple Notebook entry directories."""

from dataclasses import dataclass
from pathlib import Path

from lowkey_studies.discovery import checked_directory
from lowkey_studies.move_plan import MovePlan, plan_move
from lowkey_studies.notebook import select_entry


@dataclass(frozen=True)
class BatchMovePlan:
    """Canonical destination parent, proposed moves and unchanged entries."""

    parent: Path
    moves: tuple[MovePlan, ...]
    skipped: tuple[Path, ...]


def plan_batch_move(
    notebook_root: Path, selections: tuple[Path, ...], parent: Path
) -> BatchMovePlan:
    """Validate the entire batch without modifying the filesystem.

    The destination parent must already exist. Empty selections and entries
    already in that parent produce no moves. Paths are not identity snapshots.
    """
    root = checked_directory(notebook_root)
    if parent.is_absolute() or ".." in parent.parts:
        raise ValueError(f"Expected a Notebook-relative destination: {parent}")
    sources = sorted(
        {select_entry(root, selection).path for selection in selections},
        key=Path.as_posix,
    )
    for index, source in enumerate(sources):
        if any(
            source.is_relative_to(other) or other.is_relative_to(source)
            for other in sources[:index]
        ):
            raise ValueError(f"Overlapping selected entry: {source}")
        if parent.is_relative_to(source):
            raise ValueError(f"Destination is inside selected entry: {source}")
    checked_directory(root / parent)
    destinations: set[Path] = set()
    for source in sources:
        destination = parent / source.name
        if destination in destinations:
            raise ValueError(f"Duplicate destination: {destination}")
        destinations.add(destination)
    moves: list[MovePlan] = []
    skipped: list[Path] = []
    for source in sources:
        if source.parent == parent:
            skipped.append(source)
        else:
            moves.append(plan_move(root, source, parent))
    return BatchMovePlan(parent, tuple(moves), tuple(skipped))
