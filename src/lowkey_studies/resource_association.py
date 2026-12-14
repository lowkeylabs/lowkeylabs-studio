"""Associate acquired filenames with QMD metadata without filesystem writes."""

from collections.abc import Mapping
from copy import deepcopy
from pathlib import Path
from typing import cast

from lowkey_studies.config_loader import StudioConfig, classify
from lowkey_studies.frontmatter import edit_frontmatter
from lowkey_studies.resource_metadata import DEFAULT_COLLECTION, plan_resources
from lowkey_studies.source_association import SourceAssociation


def associate_resources(
    source: bytes,
    filenames: tuple[str, ...],
    config: StudioConfig,
    *,
    collection: str = DEFAULT_COLLECTION,
    overwrite: bool = False,
    associations: Mapping[str, SourceAssociation] | None = None,
) -> bytes:
    """Return proposed document bytes; physical acquisition is separate.

    Associations are supplied by the caller. Existing resource records
    are never reassociated.
    """
    if overwrite and collection != "image":
        raise ValueError("Overwrite is supported only for image")
    if associations and (
        collection == "image" or not associations.keys() <= set(filenames)
    ):
        raise ValueError("Associations require selected resource filenames")
    if not filenames:
        return source

    def edit(metadata: dict[str, object]) -> None:
        if collection == "image":
            if len(filenames) != 1:
                raise ValueError("Image requires exactly one file")
            filename = filenames[0]
            if (
                not filename.strip()
                or filename in {".", ".."}
                or any(char in filename for char in ("/", "\\", "\0"))
                or classify(config, Path(filename)) != "image"
            ):
                raise ValueError(f"Invalid image filename: {filename}")
            previous = metadata.get("image")
            if (
                previous is not None
                and previous is not False
                and not isinstance(previous, str)
            ):
                raise ValueError("Image must be a scalar filename or false")
            if previous and not overwrite:
                raise ValueError("Image is populated; overwrite is required")
            metadata["image"] = filename
            return
        records = plan_resources(metadata, filenames, config, collection=collection)
        if not records:
            return
        for record in records:
            association = (associations or {}).get(cast(str, record["filename"]))
            if association is not None:
                record.update(association.metadata())
        existing = metadata.get(collection)
        if existing is None:
            metadata[collection] = list(records)
        else:
            # Planning has validated the sequence. Extend a copy to avoid
            # changing other metadata that aliases the same YAML sequence.
            items = deepcopy(cast(list[object], existing))
            items.extend(records)
            metadata[collection] = items

    return edit_frontmatter(source, edit)
