"""Read-only resource validation and allocation of new metadata records."""

import re
from pathlib import Path
from typing import cast
from urllib.parse import urlsplit

from lowkey_studies.config_loader import StudioConfig, classify

DEFAULT_COLLECTION = "studio-resources"
_FIELDS = {"id", "type"}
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


def validate_url(value: object) -> str:
    """Validate an HTTP(S) locator without accessing the network."""
    if not isinstance(value, str) or any(
        char.isspace() or ord(char) < 32 or char == "\\" for char in value
    ):
        raise ValueError(f"Invalid resource URL: {value!r}")
    try:
        parts = urlsplit(value)
        _ = parts.port
        if (
            parts.scheme not in {"http", "https"}
            or not parts.hostname
            or parts.username is not None
            or parts.password is not None
        ):
            raise ValueError("Expected HTTP(S) URL without credentials")
    except ValueError as exc:
        raise ValueError(f"Invalid resource URL: {value!r}") from exc
    return value


def external_identity(item: dict[str, object]) -> tuple[str, ...] | None:
    """Return stored external identity; provider parsing is a separate step."""
    if "url" not in item:
        return None
    url = validate_url(item["url"])
    provider = item.get("provider")
    identifier = item.get("provider-id")
    if isinstance(provider, str) and isinstance(identifier, str):
        if provider == "youtube":
            return (provider, identifier)
        kind = item.get("type")
        if isinstance(kind, str):
            return (provider, kind, identifier)
    return ("url", url)


def _looks_like_collection(value: object) -> bool:
    if not isinstance(value, list):
        return False
    return any(
        isinstance(item, dict)
        and "id" in item
        and ("filename" in item or "type" in item)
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

    Other collections are recognized by id/type or legacy id/filename.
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
        seen_urls: set[str] = set()
        seen_external: set[tuple[str, ...]] = set()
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
            if "filename" in item:
                filename = _filename(item["filename"])
                if filename in seen_files:
                    raise ValueError(f"Duplicate filename in {key}: {filename}")
                seen_files.add(filename)
            for field in ("title", "type", "provider", "provider-id"):
                if field not in item:
                    continue
                field_value = item[field]
                if not isinstance(field_value, str) or not field_value.strip():
                    raise ValueError(f"Invalid resource {field} in {key}")
            if "url" in item:
                url = validate_url(item["url"])
                identity = external_identity(item)
                if url in seen_urls or (
                    identity is not None and identity in seen_external
                ):
                    raise ValueError(f"Duplicate external resource in {key}: {url}")
                seen_urls.add(url)
                if identity is not None:
                    seen_external.add(identity)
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
