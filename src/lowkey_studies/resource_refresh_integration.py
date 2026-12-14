"""Run authorized resource refresh before Notebook presentation.

No external configuration is loaded unless at least one resource explicitly
requests refresh. Results are safe to expose in build diagnostics.
"""

from collections.abc import Mapping
from dataclasses import dataclass
from pathlib import Path
from typing import cast

from lowkey_studies.config_loader import StudioConfig, load_config
from lowkey_studies.resource_refresh import RefreshResult, refresh_resource
from lowkey_studies.source_association import read_association


@dataclass(frozen=True)
class ResourceRefreshOutcome:
    collection: str
    index: int
    result: RefreshResult


def _resource_collections(
    metadata: Mapping[str, object],
) -> list[tuple[str, int, dict[str, object]]]:
    """Find local resource records, not arbitrary YAML sequences."""
    found: list[tuple[str, int, dict[str, object]]] = []
    for key, raw in metadata.items():
        if not isinstance(raw, list):
            continue
        for index, item in enumerate(cast(list[object], raw)):
            if not isinstance(item, dict):
                continue
            record = cast(dict[str, object], item)
            if key == "studio-resources" or (
                "id" in record and "type" in record and "filename" in record
            ):
                found.append((key, index, record))
    return found


def refresh_notebook_resources(
    host: Path, metadata: Mapping[str, object]
) -> tuple[ResourceRefreshOutcome, ...]:
    """Refresh live local records independently; never modify authored metadata."""
    records = _resource_collections(metadata)
    config: StudioConfig | None = None
    config_attempted = False
    results: list[ResourceRefreshOutcome] = []
    for collection, index, record in records:
        try:
            association = read_association(record)
        except ValueError:
            results.append(
                ResourceRefreshOutcome(
                    collection,
                    index,
                    RefreshResult("error", "Invalid source association"),
                )
            )
            continue
        if association is not None and association.refresh and not config_attempted:
            config_attempted = True
            project = next(
                (
                    parent
                    for parent in host.parents
                    if (parent / "_quarto.yml").is_file()
                ),
                None,
            )
            if project is not None:
                try:
                    config = load_config(project)
                except OSError, ValueError:
                    config = None
        results.append(
            ResourceRefreshOutcome(
                collection, index, refresh_resource(host.parent, record, config)
            )
        )
    return tuple(results)


def refresh_diagnostics(
    outcomes: tuple[ResourceRefreshOutcome, ...],
) -> tuple[str, ...]:
    """Return path-free diagnostics for unavailable and failed live resources."""
    return tuple(
        f"Resource refresh {item.result.status} ({item.collection} #{item.index + 1}): "
        f"{item.result.message}"
        for item in outcomes
        if item.result.status in {"unavailable", "error"}
    )
