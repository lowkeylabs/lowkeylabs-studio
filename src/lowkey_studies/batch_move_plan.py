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
    directories: tuple[Path, ...] = ()


def plan_batch_move(
    notebook_root: Path, selections: tuple[Path, ...], parent: Path
) -> BatchMovePlan:
    """Validate the entire batch without modifying the filesystem.

    Missing destination directories are recorded, never created here.
    Paths are not identity snapshots.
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
    directories = _missing_directories(root, parent)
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
            moves.append(
                MovePlan(source, parent / source.name)
                if directories
                else plan_move(root, source, parent)
            )
    return BatchMovePlan(
        parent, tuple(moves), tuple(skipped), directories if moves else ()
    )


def _missing_directories(root: Path, parent: Path) -> tuple[Path, ...]:
    missing: list[Path] = []
    relative = Path(".")
    for component in parent.parts:
        relative /= component
        directory = root / relative
        if directory.is_symlink():
            raise ValueError(f"Symbolic link is not supported: {directory}")
        if directory.exists():
            checked_directory(directory)
        else:
            missing.append(relative)
    return tuple(missing)


def create_destination(notebook_root: Path, plan: BatchMovePlan) -> tuple[Path, ...]:
    """Explicitly create planned parents after revalidating the complete batch.

    Does not move entries. Requires exclusive filesystem access by the caller;
    a failed mkdir may leave previously created empty directories.
    """
    root = checked_directory(notebook_root)
    selections = tuple(move.source for move in plan.moves) + plan.skipped
    if plan_batch_move(root, selections, plan.parent) != plan:
        raise ValueError("Batch relocation plan changed")
    for directory in plan.directories:
        checked_directory(root / directory.parent)
        (root / directory).mkdir()
    return plan.directories
