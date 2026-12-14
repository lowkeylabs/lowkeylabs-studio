"""Authorized, format-independent refresh of colocated Notebook resources.

This module performs no QMD or metadata writes. Callers decide when to execute
refresh and how to present per-resource diagnostics.
"""

import hashlib
import os
from collections.abc import Mapping
from dataclasses import dataclass
from pathlib import Path
from stat import S_IMODE
from tempfile import NamedTemporaryFile
from typing import Literal

from lowkey_studies.config_loader import StudioConfig, resolve_source
from lowkey_studies.source_association import read_association

RefreshStatus = Literal["disabled", "unchanged", "updated", "unavailable", "error"]


@dataclass(frozen=True)
class RefreshResult:
    status: RefreshStatus
    message: str = ""


def _no_symlinks(path: Path) -> None:
    """Reject symlinks in every existing component, not merely the final leaf."""
    absolute = path.absolute()
    for component in (*reversed(absolute.parents), absolute):
        if component.is_symlink():
            raise ValueError("Symbolic links are not supported for refresh")


def _digest(path: Path) -> str:
    with path.open("rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest()


def _checked_destination(entry: Path, filename: object) -> Path:
    if not isinstance(filename, str) or not filename or filename in {".", ".."}:
        raise ValueError("Invalid local resource filename")
    if (
        Path(filename).name != filename
        or "/" in filename
        or "\\" in filename
        or "\0" in filename
    ):
        raise ValueError("Invalid local resource filename")
    _no_symlinks(entry)
    if not entry.is_dir():
        raise ValueError("Notebook entry is unavailable")
    destination = entry / filename
    _no_symlinks(destination)
    if destination.exists() and not destination.is_file():
        raise ValueError("Local resource destination is not a file")
    return destination


def _checked_source(config: StudioConfig, alias: str, relative: str) -> Path:
    if alias not in config.sources:
        raise FileNotFoundError("Source configuration is unavailable")
    root = resolve_source(config, alias)
    # Reject symlinks in the configured path as well as its descendants.
    spec = config.sources[alias]
    if spec.path is not None:
        configured = Path(spec.path).expanduser()
        if not configured.is_absolute():
            configured = config.root / configured
        _no_symlinks(configured)
    _no_symlinks(root)
    source = root.joinpath(*relative.split("/"))
    _no_symlinks(source)
    if not source.resolve(strict=False).is_relative_to(root):
        raise ValueError("Source escapes configured root")
    if not source.is_file():
        raise FileNotFoundError("Original source file is unavailable")
    return source


def _atomic_copy(source: Path, destination: Path, expected: str) -> None:
    temporary: Path | None = None
    try:
        with NamedTemporaryFile(
            dir=destination.parent, prefix=".lks-refresh-", delete=False
        ) as output:
            temporary = Path(output.name)
            digest = hashlib.sha256()
            with source.open("rb") as input_file:
                while chunk := input_file.read(1024 * 1024):
                    output.write(chunk)
                    digest.update(chunk)
        if digest.hexdigest() != expected or _digest(source) != expected:
            raise ValueError("Original source changed during refresh")
        _no_symlinks(source)
        _no_symlinks(destination)
        if destination.exists():
            if not destination.is_file():
                raise ValueError("Local resource destination changed")
            temporary.chmod(S_IMODE(destination.stat().st_mode))
        # Atomic replacement only after a complete, verified staged copy.
        os.replace(temporary, destination)
        temporary = None
    finally:
        if temporary is not None:
            temporary.unlink(missing_ok=True)


def refresh_resource(
    entry: Path, record: Mapping[str, object], config: StudioConfig | None
) -> RefreshResult:
    """Refresh one resource; preserve the last local copy on ordinary failures.

    Disabled resources return before resolving any configured source. Outcomes
    deliberately omit private filesystem paths so callers can publish diagnostics.
    """
    try:
        association = read_association(record)
        if association is None or not association.refresh:
            return RefreshResult("disabled")
        destination = _checked_destination(entry, record.get("filename"))
        if config is None:
            return RefreshResult("unavailable", "Source configuration is unavailable")
        source = _checked_source(config, association.source, association.source_path)
        if source.resolve(strict=True) == destination.resolve(strict=False):
            return RefreshResult(
                "error", "Original and local resource are the same file"
            )
        expected = _digest(source)
        if destination.exists() and _digest(destination) == expected:
            return RefreshResult("unchanged")
        _atomic_copy(source, destination, expected)
        return RefreshResult("updated")
    except FileNotFoundError, NotADirectoryError:
        return RefreshResult(
            "unavailable", "Original source or local directory is unavailable"
        )
    except (OSError, ValueError) as exc:
        # No path or exception text is exposed in a published diagnostic.
        if (
            isinstance(exc, ValueError)
            and str(exc) == "Original and local resource are the same file"
        ):
            return RefreshResult("error", str(exc))
        return RefreshResult("error", "Resource refresh failed validation or I/O")
