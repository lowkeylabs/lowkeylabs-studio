"""Plan and associate external resource records."""

from copy import deepcopy
from typing import cast

from lowkey_studies.config_loader import StudioConfig
from lowkey_studies.frontmatter import edit_frontmatter
from lowkey_studies.resource_metadata import (
    DEFAULT_COLLECTION,
    external_identity,
    plan_resources,
)


def _collection_records(
    metadata: dict[str, object],
    collection: str,
) -> list[dict[str, object]]:
    value = metadata.get(collection)

    if value is None:
        return []

    # The caller has already validated the collection.
    return cast(list[dict[str, object]], value)


def is_duplicate(
    metadata: dict[str, object],
    candidate: dict[str, object],
    config: StudioConfig,
    *,
    collection: str = DEFAULT_COLLECTION,
) -> bool:
    """Validate existing metadata and identify duplicate URLs."""
    plan_resources(
        metadata,
        (),
        config,
        collection=collection,
    )

    identity = external_identity(candidate)

    for record in _collection_records(metadata, collection):
        if "url" in candidate and record.get("url") == candidate["url"]:
            return True

        if identity is not None and external_identity(record) == identity:
            return True

    return False


def plan_external_resource(
    metadata: dict[str, object],
    candidate: dict[str, object],
    config: StudioConfig,
    *,
    collection: str = DEFAULT_COLLECTION,
) -> dict[str, object] | None:
    """Allocate and validate a candidate without changing metadata."""
    if "id" in candidate:
        raise ValueError("External resource ID is allocated automatically")

    if is_duplicate(
        metadata,
        candidate,
        config,
        collection=collection,
    ):
        return None

    # Reuse the existing entry-wide ID allocation mechanism.
    probe = "__external_resource_allocation__.tmp"

    existing = _collection_records(metadata, collection)

    while any(item.get("filename") == probe for item in existing):
        probe = "_" + probe

    allocation = plan_resources(
        metadata,
        (probe,),
        config,
        collection=collection,
    )

    record = {
        "id": allocation[0]["id"],
        **candidate,
    }

    proposed = deepcopy(metadata)
    records = deepcopy(existing)
    records.append(record)
    proposed[collection] = records

    plan_resources(
        proposed,
        (),
        config,
        collection=collection,
    )

    return record


def associate_external_resource(
    source: bytes,
    candidate: dict[str, object],
    config: StudioConfig,
    *,
    collection: str = DEFAULT_COLLECTION,
) -> bytes:
    """Return proposed QMD bytes without writing files."""

    def edit(metadata: dict[str, object]) -> None:
        record = plan_external_resource(
            metadata,
            candidate,
            config,
            collection=collection,
        )

        if record is None:
            return

        records = deepcopy(_collection_records(metadata, collection))
        records.append(record)
        metadata[collection] = records

    return edit_frontmatter(source, edit)
