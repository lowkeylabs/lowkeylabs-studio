"""Deterministic normalization of Notebook front matter."""

from datetime import date, datetime
from typing import cast

from ruamel.yaml.comments import CommentedMap

from lowkey_studies.frontmatter import edit_frontmatter
from lowkey_studies.metadata_policy import MetadataPolicy


def _reorder(
    mapping: dict[str, object],
    preferred: tuple[str, ...],
) -> None:
    """Order known fields, retaining unknown fields in relative order."""
    keys = tuple(
        dict.fromkeys(
            (
                *(key for key in preferred if key in mapping),
                *mapping,
            )
        )
    )

    if tuple(mapping) == keys:
        return

    if isinstance(mapping, CommentedMap):
        for key in keys:
            mapping.move_to_end(key)  # pyright: ignore[reportUnknownMemberType]
        return

    values = [(key, mapping[key]) for key in keys]
    mapping.clear()
    mapping.update(values)


def _normalize_categories(metadata: dict[str, object]) -> None:
    """Convert valid scalar categories to a sequence."""
    value = metadata.get("categories")

    if isinstance(value, str) and value.strip():
        metadata["categories"] = [value]


def _normalize_dates(metadata: dict[str, object]) -> None:
    """Represent known calendar dates in ISO format."""
    for field in ("date", "date-modified"):
        value = metadata.get(field)

        if isinstance(value, date) and not isinstance(value, datetime):
            metadata[field] = value.isoformat()


def _apply_defaults(
    metadata: dict[str, object],
    policy: MetadataPolicy,
) -> None:
    """Apply configured nonhistorical defaults to absent fields."""
    for field, value in policy.defaults:
        if field in ("date", "date-modified"):
            continue
        if field not in metadata:
            metadata[field] = value


def _normalize_resources(
    metadata: dict[str, object],
    policy: MetadataPolicy,
) -> None:
    """Order resource properties without changing resource identities."""
    resources = metadata.get("studio-resources")

    if not isinstance(resources, list):
        return

    for resource in cast(list[object], resources):
        if not isinstance(resource, dict):
            continue

        mapping = cast(dict[object, object], resource)

        if not all(isinstance(key, str) for key in mapping):
            continue

        _reorder(
            cast(dict[str, object], mapping),
            policy.resource_field_order,
        )


def normalize_metadata(
    metadata: dict[str, object],
    policy: MetadataPolicy,
) -> None:
    """Apply safe normalization rules to an existing metadata mapping."""
    _apply_defaults(metadata, policy)
    _normalize_categories(metadata)
    _normalize_dates(metadata)
    _normalize_resources(metadata, policy)
    _reorder(metadata, policy.field_order)


def normalize_document(
    source: bytes,
    policy: MetadataPolicy,
) -> bytes:
    """Return normalized document bytes without modifying the source."""

    def edit(metadata: dict[str, object]) -> None:
        normalize_metadata(metadata, policy)

    return edit_frontmatter(source, edit)
