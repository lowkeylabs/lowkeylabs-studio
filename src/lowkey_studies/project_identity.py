"""Read the embedded identity from an XS archive."""

import json
from pathlib import Path
from typing import cast
from zipfile import BadZipFile, ZipFile


def _unique_object(pairs: list[tuple[str, object]]) -> dict[str, object]:
    result: dict[str, object] = {}
    for key, value in pairs:
        if key in result:
            raise ValueError(f"Duplicate JSON key: {key}")
        result[key] = value
    return result


def read_project_id(path: Path) -> str | None:
    """Return an optional project ID; reject malformed project records."""
    try:
        with ZipFile(path) as archive:
            if archive.namelist().count("project.json") != 1:
                raise ValueError("Expected exactly one project.json record")
            metadata: object = json.loads(
                archive.read("project.json"), object_pairs_hook=_unique_object
            )
        if not isinstance(metadata, dict):
            raise ValueError("Expected a JSON object")
        identity = cast(dict[str, object], metadata).get("projectId")
        if identity is None:
            return None
        if not isinstance(identity, str) or not identity.strip():
            raise ValueError("Expected a nonempty project ID")
        return identity
    except (BadZipFile, ValueError, RuntimeError, NotImplementedError) as exc:
        raise ValueError(f"Invalid XS project {path}: {exc}") from exc
