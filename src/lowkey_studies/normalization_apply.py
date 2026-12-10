"""Plan and apply explicit Notebook normalization changes."""

import os
import stat
from dataclasses import dataclass
from pathlib import Path
from tempfile import NamedTemporaryFile

from lowkey_studies.metadata_normalize import normalize_document
from lowkey_studies.metadata_policy import MetadataPolicy


@dataclass(frozen=True)
class NormalizationChange:
    path: Path
    before: bytes
    after: bytes


def plan_normalization(
    paths: tuple[Path, ...], policy: MetadataPolicy
) -> tuple[NormalizationChange, ...]:
    changes: list[NormalizationChange] = []
    for path in paths:
        if path.is_symlink() or not path.is_file():
            raise ValueError(f"Not a regular document: {path}")
        before = path.read_bytes()
        after = normalize_document(before, policy)
        if before != after:
            changes.append(NormalizationChange(path, before, after))
    return tuple(changes)


def _check(change: NormalizationChange) -> None:
    if change.path.is_symlink() or change.path.read_bytes() != change.before:
        raise ValueError(f"Document changed since preview: {change.path}")


def apply_normalization(changes: tuple[NormalizationChange, ...]) -> int:
    """Preflight all changes, then replace each document atomically."""
    for change in changes:
        _check(change)
    completed = 0
    for change in changes:
        temporary: Path | None = None
        try:
            with NamedTemporaryFile(dir=change.path.parent, delete=False) as stream:
                temporary = Path(stream.name)
                stream.write(change.after)
                stream.flush()
                os.fsync(stream.fileno())
            temporary.chmod(stat.S_IMODE(change.path.stat().st_mode))
            _check(change)
            temporary.replace(change.path)
            completed += 1
        except (OSError, ValueError) as exc:
            raise ValueError(
                f"Normalization stopped after {completed} document(s): {exc}"
            ) from exc
        finally:
            if temporary is not None:
                temporary.unlink(missing_ok=True)
    return completed
