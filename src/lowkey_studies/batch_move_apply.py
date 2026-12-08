"""Explicit batch relocation with observable partial completion."""

from dataclasses import dataclass
from pathlib import Path

from lowkey_studies.batch_move_plan import BatchMovePlan, plan_batch_move
from lowkey_studies.discovery import checked_directory
from lowkey_studies.move_apply import apply_move
from lowkey_studies.move_plan import MovePlan


@dataclass(frozen=True)
class BatchMoveResult:
    completed: tuple[MovePlan, ...]
    skipped: tuple[Path, ...]
    directories: tuple[Path, ...]


class BatchMoveError(OSError):
    """Application stopped; completed operations are not rolled back."""

    def __init__(
        self, cause: Exception, result: BatchMoveResult, pending: tuple[MovePlan, ...]
    ) -> None:
        super().__init__(f"Batch relocation stopped: {cause}")
        self.result = result
        self.pending = pending


def apply_batch_move(notebook_root: Path, plan: BatchMovePlan) -> BatchMoveResult:
    """Revalidate before writes, then create parents and rename in plan order.

    Requires exclusive filesystem access. No rollback or copy/delete fallback.
    """
    root = checked_directory(notebook_root)
    selections = tuple(move.source for move in plan.moves) + plan.skipped
    if plan_batch_move(root, selections, plan.parent) != plan:
        raise ValueError("Batch relocation plan changed")
    directories: list[Path] = []
    completed: list[MovePlan] = []
    try:
        for directory in plan.directories:
            checked_directory(root / directory.parent)
            (root / directory).mkdir()
            directories.append(directory)
        for move in plan.moves:
            apply_move(root, move)
            completed.append(move)
    except (OSError, ValueError) as exc:
        result = BatchMoveResult(tuple(completed), plan.skipped, tuple(directories))
        raise BatchMoveError(exc, result, plan.moves[len(completed) :]) from exc
    return BatchMoveResult(tuple(completed), plan.skipped, tuple(directories))
