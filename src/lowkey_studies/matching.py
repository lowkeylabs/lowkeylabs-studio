"""Read-only exact-content matching of intake and curated projects."""

from pathlib import Path

from lowkey_studies.discovery import (
    discover_intake_projects,
    discover_studies,
    discover_study_projects,
)
from lowkey_studies.fingerprints import file_fingerprint


def match_projects(
    repository_root: Path, source: Path | None = None
) -> dict[Path, tuple[Path, ...]]:
    """Return all exact curated matches for each selected intake project."""
    intake = discover_intake_projects(repository_root, source)
    if not intake:
        return {}

    index: dict[str, list[Path]] = {}
    for study in discover_studies(repository_root / "studies"):
        for project in discover_study_projects(study):
            index.setdefault(file_fingerprint(project), []).append(project)

    return {
        project: tuple(index.get(file_fingerprint(project), [])) for project in intake
    }
