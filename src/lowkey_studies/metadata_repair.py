"""Explicit, in-memory repairs of selected Notebook metadata fields."""

import csv
from datetime import date
from pathlib import Path
from typing import cast

from lowkey_studies.frontmatter import edit_frontmatter
from lowkey_studies.resource_metadata import validate_url

EDITABLE_FIELDS = frozenset(
    {
        "title",
        "description",
        "author",
        "date",
        "categories",
        "image",
        "image-alt",
        "abstract",
    }
)


def _categories(answer: str) -> list[str]:
    try:
        items = next(csv.reader([answer], skipinitialspace=True, strict=True))
    except csv.Error as exc:
        raise ValueError(f"Invalid category list: {exc}") from exc
    result: dict[str, str] = {}
    for item in items:
        name = item.strip()
        if not name:
            continue
        result.setdefault(name.casefold(), name)
    if not result:
        raise ValueError("At least one category is required")
    return list(result.values())


def _image(value: str, folder: Path) -> str:
    if value.startswith(("http://", "https://")):
        return validate_url(value)
    if not value or "\\" in value or "\0" in value:
        raise ValueError("Image must be a local filename or HTTP(S) URL")
    path = Path(value)
    if path.is_absolute() or ".." in path.parts:
        raise ValueError("Image must remain inside the Notebook entry")
    if any(
        (folder / Path(*path.parts[:i])).is_symlink()
        for i in range(1, len(path.parts) + 1)
    ):
        raise ValueError("Image must not follow symbolic links")
    if not (folder / path).is_file():
        raise ValueError("Image file does not exist in the Notebook entry")
    return value


def parse_answer(field: str, answer: str, folder: Path) -> object:
    """Validate an editorial answer without changing the document."""
    if field not in EDITABLE_FIELDS:
        raise ValueError(f"Field is not editable through repair: {field}")
    value = answer.strip()
    if not value:
        raise ValueError(f"{field} cannot be empty")
    if field == "categories":
        return _categories(value)
    if field == "date":
        try:
            if date.fromisoformat(value).isoformat() != value:
                raise ValueError("Date must use YYYY-MM-DD")
        except ValueError as exc:
            raise ValueError("Date must be a real ISO date (YYYY-MM-DD)") from exc
    if field == "image":
        if value.casefold() == "false":
            return False
        return _image(value, folder)
    return value


def repair_document(
    source: bytes, updates: dict[str, object], *, explicit: bool = False
) -> bytes:
    """Change only explicitly authorized fields; preserve other metadata and body."""
    unknown = updates.keys() - EDITABLE_FIELDS
    if unknown and not explicit:
        raise ValueError(f"Unsupported repair fields: {', '.join(sorted(unknown))}")

    def edit(metadata: dict[str, object]) -> None:
        for field, value in updates.items():
            if field in {"resources", "studio-resources"} or any(
                _resource_collection(item) for item in (metadata.get(field), value)
            ):
                raise ValueError(f"Protected resource field: {field}")
            metadata[field] = value

    return edit_frontmatter(source, edit)


def _resource_collection(value: object) -> bool:
    return isinstance(value, list) and any(
        isinstance(item, dict)
        and "id" in item
        and ("type" in item or "filename" in item)
        for item in cast(list[object], value)
    )
