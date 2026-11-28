"""Read the embedded identity from an XS archive."""

from pathlib import Path
from zipfile import BadZipFile

from lowkey_xs.archive import XSArchive
from lowkey_xs.records import string


def read_project_id(path: Path) -> str | None:
    """Return an optional project ID; reject malformed project records."""
    try:
        with XSArchive(path) as archive:
            identity = archive.object("project.json").get("projectId")
        return None if identity is None else string(identity)
    except (BadZipFile, ValueError, RuntimeError, NotImplementedError) as exc:
        raise ValueError(f"Invalid XS project {path}: {exc}") from exc
