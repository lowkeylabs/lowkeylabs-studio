"""Read-only editorial audit of selected Notebook entries."""

from dataclasses import dataclass
from datetime import date, datetime
from pathlib import Path
from typing import cast

from lowkey_studies.config_loader import StudioConfig
from lowkey_studies.local_image import local_image
from lowkey_studies.metadata_policy import MetadataPolicy, resolve_expectations
from lowkey_studies.notebook import NotebookEntry
from lowkey_studies.resource_metadata import plan_resources


@dataclass(frozen=True)
class Finding:
    severity: str
    field: str
    message: str


def _text(value: object) -> bool:
    return isinstance(value, str) and bool(value.strip())


def _strings(value: object) -> tuple[str, ...]:
    if isinstance(value, str):
        return (value,) if value.strip() else ()
    if isinstance(value, list):
        return tuple(
            item
            for item in cast(list[object], value)
            if isinstance(item, str) and item.strip()
        )
    return ()


def _date(value: object) -> bool:
    if isinstance(value, date) and not isinstance(value, datetime):
        return True
    if not isinstance(value, str):
        return False
    try:
        return date.fromisoformat(value).isoformat() == value
    except ValueError:
        return False


def _local(folder: Path, value: object) -> bool:
    if not isinstance(value, str) or not value or "\\" in value or "\0" in value:
        return False
    relative = Path(value)
    if relative.is_absolute() or ".." in relative.parts:
        return False
    path = folder / relative
    return path.is_file() and not any(
        (folder / Path(*relative.parts[:i])).is_symlink()
        for i in range(1, len(relative.parts) + 1)
    )


def audit_entry(
    entry: NotebookEntry, folder: Path, policy: MetadataPolicy, config: StudioConfig
) -> tuple[Finding, ...]:
    metadata = entry.metadata
    categories = _strings(metadata.get("categories"))
    expectations = resolve_expectations(policy, categories)
    findings: list[Finding] = []
    for severity, fields in (
        ("required", expectations.required),
        ("recommended", expectations.recommended),
    ):
        for field in fields:
            value = metadata.get(field)
            if value is None or value == "" or value == [] or value == {}:
                findings.append(Finding(severity, field, "Missing field"))
    for field in ("title", "description", "abstract", "image-alt"):
        if field in metadata and not _text(metadata[field]):
            findings.append(Finding("invalid", field, "Expected nonempty text"))
    for field in ("date", "date-modified"):
        if field in metadata and not _date(metadata[field]):
            findings.append(Finding("invalid", field, "Expected ISO calendar date"))

    raw = metadata.get("categories")
    if "categories" in metadata and (
        not categories
        or (isinstance(raw, list) and len(categories) != len(cast(list[object], raw)))
    ):
        findings.append(Finding("invalid", "categories", "Expected category names"))

    if "image" in metadata and metadata["image"] is not False:
        image = metadata["image"]
        if local_image(folder, image) is None:
            findings.append(
                Finding("resource", "image", "Page image needs a local file")
            )
        if not _text(metadata.get("image-alt")):
            findings.append(
                Finding("recommended", "image-alt", "Missing image alt text")
            )
    try:
        plan_resources(metadata, (), config)
    except ValueError as exc:
        findings.append(Finding("invalid", "studio-resources", str(exc)))
    raw_resources = metadata.get("studio-resources", [])
    records = (
        [
            cast(dict[str, object], item)
            for item in cast(list[object], raw_resources)
            if isinstance(item, dict)
        ]
        if isinstance(raw_resources, list)
        else []
    )
    for record in records:
        label = f"studio-resources[{record.get('id')}]"
        if record.get("type") == "image":
            if local_image(folder, record.get("filename")) is None:
                findings.append(Finding("resource", label, "Image needs a local file"))
        elif "filename" in record and not _local(folder, record["filename"]):
            findings.append(Finding("resource", label, "Unavailable local file"))
    for name in expectations.named_images:
        matches = [record for record in records if record.get("id-name") == name]
        if len(matches) != 1:
            findings.append(
                Finding("resource", name, "Expected exactly one named image")
            )
        elif matches[0].get("type") != "image":
            findings.append(Finding("resource", name, "Named resource is not an image"))
        elif local_image(folder, matches[0].get("filename")) is None:
            findings.append(Finding("resource", name, "Named image needs a local file"))
    return tuple(findings)
