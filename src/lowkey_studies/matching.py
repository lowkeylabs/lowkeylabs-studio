"""Read-only exact-content matching and project classification."""

from dataclasses import dataclass
from pathlib import Path
from typing import Literal

from lowkey_studies.discovery import (
    NOTEBOOK_ROOT,
    discover_intake_projects,
    discover_studies,
    discover_study_projects,
)
from lowkey_studies.fingerprints import file_fingerprint
from lowkey_studies.project_identity import read_project_id


def match_projects(
    repository_root: Path, source: Path | None = None
) -> dict[Path, tuple[Path, ...]]:
    """Return all exact curated matches for each selected intake project."""
    intake = discover_intake_projects(repository_root, source)
    if not intake:
        return {}

    index: dict[str, list[Path]] = {}
    for study in discover_studies(repository_root / NOTEBOOK_ROOT):
        for project in discover_study_projects(study):
            index.setdefault(file_fingerprint(project), []).append(project)

    return {
        project: tuple(index.get(file_fingerprint(project), [])) for project in intake
    }


@dataclass(frozen=True)
class ProjectMatch:
    """Classification and supporting curated paths."""

    status: Literal["identical", "changed", "ambiguous", "new"]
    matches: tuple[Path, ...]


def classify_projects(
    repository_root: Path, source: Path | None = None
) -> dict[Path, ProjectMatch]:
    """Classify intake against curated files without changing either."""
    exact = match_projects(repository_root, source)
    if not exact:
        return {}
    curated = tuple(
        project
        for study in discover_studies(repository_root / NOTEBOOK_ROOT)
        for project in discover_study_projects(study)
    )
    identities = (
        {project: read_project_id(project) for project in curated}
        if any(not matches for matches in exact.values())
        else {}
    )
    result: dict[Path, ProjectMatch] = {}
    for project, matches in exact.items():
        if matches:
            result[project] = ProjectMatch("identical", matches)
            continue
        identity = read_project_id(project)
        related = tuple(
            candidate
            for candidate in curated
            if identity is not None and identities[candidate] == identity
        )
        names = tuple(
            candidate
            for candidate in curated
            if candidate.name.casefold() == project.name.casefold()
        )
        candidates = tuple(sorted(set(related) | set(names)))
        if len(related) == 1 and candidates == related:
            result[project] = ProjectMatch("changed", related)
        elif candidates or identity is None or None in identities.values():
            result[project] = ProjectMatch("ambiguous", candidates)
        else:
            result[project] = ProjectMatch("new", ())
    return result
