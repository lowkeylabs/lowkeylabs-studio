"""Repository-local, ordered snapshot of displayed entry paths."""

import json
from pathlib import Path
from tempfile import NamedTemporaryFile
from typing import cast

from lowkey_studies.discovery import checked_directory

CACHE_NAME = ".lks-listing.json"


def _cache_path(repository_root: Path) -> Path:
    path = checked_directory(repository_root) / CACHE_NAME
    if path.is_symlink() or (path.exists() and not path.is_file()):
        raise ValueError(f"Invalid listing cache: {path}")
    return path


def _validate(paths: tuple[Path, ...]) -> None:
    for path in paths:
        if (
            path.is_absolute()
            or not path.parts
            or ".." in path.parts
            or "\x00" in str(path)
        ):
            raise ValueError(f"Invalid cached entry path: {path}")
    if len(set(paths)) != len(paths):
        raise ValueError("Duplicate cached entry paths")


def save_listing(repository_root: Path, paths: tuple[Path, ...]) -> None:
    """Replace the cache atomically, preserving the displayed order."""
    _validate(paths)
    path = _cache_path(repository_root)
    temporary: Path | None = None
    try:
        with NamedTemporaryFile(
            mode="w",
            encoding="utf-8",
            dir=path.parent,
            prefix=".lks-listing-",
            delete=False,
        ) as file:
            temporary = Path(file.name)
            json.dump([entry.as_posix() for entry in paths], file)
            file.write("\n")
        _cache_path(repository_root)
        temporary.replace(path)
    finally:
        if temporary is not None:
            temporary.unlink(missing_ok=True)


def load_listing(repository_root: Path) -> tuple[Path, ...] | None:
    """Return saved paths, or None if no listing has been saved."""
    path = _cache_path(repository_root)
    try:
        raw = path.read_text(encoding="utf-8")
    except FileNotFoundError:
        return None
    value: object = json.loads(raw)
    if not isinstance(value, list):
        raise ValueError("Expected a listing cache array")
    paths: list[Path] = []
    for item in cast(list[object], value):
        if not isinstance(item, str) or "\x00" in item:
            raise ValueError("Expected a cached entry path string")
        paths.append(Path(item))
    result = tuple(paths)
    _validate(result)
    return result


def clear_listing(repository_root: Path) -> None:
    """Invalidate the last listing; missing cache is harmless."""
    _cache_path(repository_root).unlink(missing_ok=True)
