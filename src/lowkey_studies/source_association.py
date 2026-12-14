"""Read-only source association model for colocated resources."""

import re
from collections.abc import Mapping
from dataclasses import dataclass
from pathlib import Path, PureWindowsPath
from typing import Literal

from lowkey_studies.config_loader import StudioConfig, resolve_source


@dataclass(frozen=True)
class SourceAssociation:
    source: str
    source_path: str
    refresh: bool = False

    def __post_init__(self) -> None:
        if not re.fullmatch(r"[A-Za-z0-9_-]+", self.source):
            raise ValueError("Invalid source alias")
        if (
            not self.source_path.strip()
            or "\\" in self.source_path
            or "\0" in self.source_path
            or PureWindowsPath(self.source_path).drive
            or any(p in {"", ".", ".."} for p in self.source_path.split("/"))
        ):
            raise ValueError("Invalid source-relative path")
        if type(self.refresh) is not bool:
            raise ValueError("Refresh must be Boolean")

    def metadata(self) -> dict[str, object]:
        return {
            "source": self.source,
            "source-path": self.source_path,
            "refresh": self.refresh,
        }


def read_association(record: Mapping[str, object]) -> SourceAssociation | None:
    """Validate metadata without accessing external files or configuration."""
    refresh = record.get("refresh", False)
    if not isinstance(refresh, bool):
        raise ValueError("Refresh must be Boolean")
    if "source" not in record and "source-path" not in record:
        if refresh:
            raise ValueError("Refresh requires a source association")
        return None
    source = record.get("source")
    path = record.get("source-path")
    if not isinstance(source, str) or not isinstance(path, str):
        raise ValueError("Source and source-path must be strings")
    return SourceAssociation(source, path, refresh)


def association_state(
    association: SourceAssociation | None,
) -> Literal["independent", "live", "archived"]:
    if association is None:
        return "independent"
    return "live" if association.refresh else "archived"


def identify_source(
    config: StudioConfig, selected: Path, *, requested: str | None = None
) -> SourceAssociation | None:
    """Identify a resolved runtime file using configured roots only."""
    selected = selected.resolve(strict=True)
    if not selected.is_file():
        raise ValueError("Expected regular selected file")
    matches: list[tuple[int, bool, str, str]] = []
    for name in config.sources:
        try:
            root = resolve_source(config, name)
        except OSError, ValueError:
            continue
        if selected.is_relative_to(root):
            matches.append(
                (
                    -len(root.parts),
                    name != requested,
                    name,
                    selected.relative_to(root).as_posix(),
                )
            )
    if not matches:
        return None
    _, _, name, relative = min(matches)
    return SourceAssociation(name, relative)
