"""Discover and extract colocated XS projects without modifying resources."""

from collections.abc import Mapping
from dataclasses import dataclass
from pathlib import Path, PureWindowsPath

from lowkey_studies.presentation import resources_for
from lowkey_xs import Project, extract_project


@dataclass(frozen=True)
class XSResult:
    filename: str
    project: Project | None
    error: str | None = None


def _names(metadata: Mapping[str, object]) -> tuple[str, ...]:
    return tuple(
        name
        for resource in resources_for(metadata, "project")
        if isinstance(name := resource.get("filename"), str)
        and name.lower().endswith(".xs")
        and Path(name).name == name
        and not any(char in name for char in ("/", "\\", "\0"))
        and not PureWindowsPath(name).drive
    )


def _available(path: Path) -> bool:
    try:
        return not path.is_symlink() and path.is_file()
    except OSError:
        return False


def xs_files(metadata: Mapping[str, object], host: Path) -> tuple[Path, ...]:
    """Return available local XS paths in authored resource order."""
    return tuple(
        path for name in _names(metadata) if _available(path := host.parent / name)
    )


def xs_projects(metadata: Mapping[str, object], host: Path) -> tuple[XSResult, ...]:
    """Extract each safe local XS candidate, isolating ordinary file failures."""
    results: list[XSResult] = []
    for name in _names(metadata):
        path = host.parent / name
        if not _available(path):
            results.append(XSResult(name, None, "Local XS file unavailable"))
            continue
        try:
            project = extract_project(path)
        except ValueError, OSError:
            # Native exceptions can include private absolute paths.
            results.append(XSResult(name, None, "Invalid or unreadable XS project"))
        else:
            results.append(XSResult(name, project))
    return tuple(results)
