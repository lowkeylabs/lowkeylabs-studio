"""Explicit template-driven note creation."""

import re
from collections.abc import Callable
from datetime import datetime
from pathlib import Path
from tempfile import TemporaryDirectory
from typing import cast

from ruamel.yaml import YAML
from ruamel.yaml.error import YAMLError

from lowkey_studies.discovery import checked_directory


def note_folder(name: str | None = None, *, now: datetime | None = None) -> str:
    """Derive a single safe folder component from a name or local timestamp."""
    if name is None:
        return f"note-{(now or datetime.now()):%Y%m%d-%H%M%S}"
    if "/" in name or "\\" in name:
        raise ValueError("Note name must not contain path separators")
    slug = re.sub(r"[^a-z0-9]+", "-", name.casefold()).strip("-")
    if not slug:
        raise ValueError("Note name must contain letters or digits")
    return slug


def available_note_folder(notes: Path, base: str) -> Path:
    """Return the first unused folder, including numeric suffixes as needed."""
    if note_folder(base) != base:
        raise ValueError(f"Invalid note folder: {base}")
    candidate = notes / base
    number = 0
    while candidate.exists() or candidate.is_symlink():
        number += 1
        candidate = notes / f"{base}-{number}"
    return candidate


def create_note(
    notebook_root: Path,
    name: str | None = None,
    *,
    now: datetime | None = None,
    populate: Callable[[bytes], bytes] | None = None,
    prepare_entry: Callable[[Path], None] | None = None,
    confirmed_folder: Callable[[], str] | None = None,
) -> Path:
    """Create from a validated template, optionally populating it before writing."""
    notes = checked_directory(checked_directory(notebook_root) / "notes")
    template = notes / "_index.qmd"
    if template.is_symlink():
        raise ValueError(f"Symbolic link is not supported: {template}")
    if not template.is_file():
        raise FileNotFoundError(template)
    source = template.read_bytes()
    lines = source.decode("utf-8-sig").splitlines()
    if not lines or lines[0].rstrip() != "---":
        raise ValueError("Creation template requires YAML front matter")
    for end in range(1, len(lines)):
        if lines[end].rstrip() == "---":
            break
    else:
        raise ValueError("Unterminated creation template front matter")
    yaml = YAML(typ="safe")
    yaml.allow_duplicate_keys = False
    try:
        metadata: object = yaml.load("\n".join(lines[1:end]))  # pyright: ignore[reportUnknownMemberType]
    except YAMLError as exc:
        raise ValueError(f"Invalid creation template YAML: {exc}") from exc
    if not isinstance(metadata, dict) or not all(
        isinstance(key, str) for key in cast(dict[object, object], metadata)
    ):
        raise ValueError("Creation template requires a YAML mapping with string keys")
    destination = available_note_folder(notes, note_folder(name, now=now))
    if populate is not None:
        source = populate(source)
    if confirmed_folder is not None:
        folder = confirmed_folder()
        if note_folder(folder) != folder:
            raise ValueError(f"Invalid note folder: {folder}")
        destination = notes / folder
    if destination.exists() or destination.is_symlink():
        raise FileExistsError(destination)
    if prepare_entry is not None:
        # Stage privately beside the final entry; publish only after validation.
        with TemporaryDirectory(dir=notes, prefix=".lks-new-") as temporary:
            staged = Path(temporary) / "entry"
            staged.mkdir()
            (staged / "index.qmd").write_bytes(source)
            prepare_entry(staged)
            if destination.exists() or destination.is_symlink():
                raise FileExistsError(destination)
            staged.rename(destination)
        return destination / "index.qmd"
    destination.mkdir()
    document = destination / "index.qmd"
    try:
        stream = document.open("xb")
    except OSError:
        if not document.exists():
            destination.rmdir()
        raise
    try:
        with stream:
            stream.write(source)
    except OSError:
        document.unlink()
        destination.rmdir()
        raise
    return document
