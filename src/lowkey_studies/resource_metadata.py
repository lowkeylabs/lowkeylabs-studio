"""Read-only resource validation and allocation of new metadata records."""

import re
from pathlib import Path
from typing import cast

from lowkey_studies.config_loader import StudioConfig, classify

DEFAULT_COLLECTION = "studio-resources"
_FIELDS = {"id", "filename", "title", "type"}
_RESERVED = {
    "resources",
    "image",
    "title",
    "subtitle",
    "author",
    "date",
    "categories",
    "description",
    "format",
    "execute",
    "listing",
    "bibliography",
    "keywords",
}


def _filename(value: object) -> str:
    if (
        not isinstance(value, str)
        or not value.strip()
        or value in {".", ".."}
        or any(char in value for char in ("/", "\\", "\0"))
    ):
        raise ValueError(f"Invalid resource filename: {value!r}")
    return value


def _looks_like_collection(value: object) -> bool:
    if not isinstance(value, list):
        return False
    return any(
        isinstance(item, dict) and "id" in item and "filename" in item
        for item in cast(list[object], value)
    )


def _records(value: object, collection: str) -> tuple[dict[str, object], ...]:
    if value is None:
        return ()
    if not isinstance(value, list):
        raise ValueError(f"Resource collection {collection} must be a list")
    result: list[dict[str, object]] = []
    for item in cast(list[object], value):
        if not isinstance(item, dict):
            raise ValueError(f"Invalid resource mapping in {collection}")
        mapping = cast(dict[str, object], item)
        if not _FIELDS.issubset(mapping):
            raise ValueError(f"Missing resource fields in {collection}")
        result.append(mapping)
    return tuple(result)


def plan_resources(
    metadata: dict[str, object],
    filenames: tuple[str, ...],
    config: StudioConfig,
    *,
    collection: str = DEFAULT_COLLECTION,
) -> tuple[dict[str, object], ...]:
    """Validate entry-wide identities and return only new records; never edit input.

    Other collections are recognized by mappings containing id and filename.
    File-byte equality and destination safety are separate acquisition checks.
    """
    if not collection.strip() or collection in _RESERVED:
        raise ValueError(f"Unsupported resource collection: {collection}")
    ids: set[int] = set()
    names: set[str] = set()
    associated: set[str] = set()
    for key in dict.fromkeys((DEFAULT_COLLECTION, collection, *metadata)):
        value = metadata.get(key)
        if key not in {DEFAULT_COLLECTION, collection} and (
            key in _RESERVED or not _looks_like_collection(value)
        ):
            continue
        seen_files: set[str] = set()
        for item in _records(value, key):
            number = item["id"]
            if (
                not isinstance(number, int)
                or isinstance(number, bool)
                or number <= 0
                or number in ids
            ):
                raise ValueError(f"Invalid or duplicate resource ID: {number!r}")
            ids.add(number)
            if "id-name" in item:
                name = item["id-name"]
                if (
                    not isinstance(name, str)
                    or not re.fullmatch(r"[A-Za-z0-9_-]+", name)
                    or name.isdecimal()
                    or name in names
                ):
                    raise ValueError(f"Invalid or duplicate resource ID-name: {name!r}")
                names.add(name)
            filename = _filename(item["filename"])
            if filename in seen_files:
                raise ValueError(f"Duplicate filename in {key}: {filename}")
            seen_files.add(filename)
            for field in ("title", "type"):
                field_value = item[field]
                if not isinstance(field_value, str) or not field_value.strip():
                    raise ValueError(f"Invalid resource {field} in {key}")
        if key == collection:
            associated = seen_files
    next_id = max(ids, default=0) + 1
    result: list[dict[str, object]] = []
    for filename in filenames:
        filename = _filename(filename)
        if filename in associated:
            continue
        associated.add(filename)
        path = Path(filename)
        result.append(
            {
                "id": next_id,
                "filename": filename,
                "title": path.stem,
                "type": classify(config, path),
            }
        )
        next_id += 1
    return tuple(result)
