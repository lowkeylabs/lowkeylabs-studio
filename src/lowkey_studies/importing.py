"""Explicit, non-overwriting import of native projects."""

import re
from collections import defaultdict
from dataclasses import dataclass
from pathlib import Path
from shutil import copyfileobj
from typing import Literal

from lowkey_studies.discovery import DEFAULT_GROUP, NOTEBOOK_ROOT
from lowkey_studies.fingerprints import file_fingerprint
from lowkey_studies.matching import classify_projects
from lowkey_studies.project_identity import read_project_id


@dataclass(frozen=True)
class ImportResult:
    """Import outcome and supporting paths."""

    status: Literal["imported", "identical", "changed", "ambiguous", "collision"]
    destination: Path | None = None
    matches: tuple[Path, ...] = ()


def _folder_name(project: Path) -> str:
    return re.sub(r"[^a-z0-9_-]+", "_", project.stem.lower()).strip("_-")


def import_projects(
    repository_root: Path, source: Path | None = None
) -> dict[Path, ImportResult]:
    """Preflight selected projects, then copy eligible sources unchanged."""
    classified = classify_projects(repository_root, source)
    if not classified:
        return {}
    notes = repository_root.resolve() / NOTEBOOK_ROOT / DEFAULT_GROUP
    occupied: set[str] = set()

    if notes.exists():
        occupied.update(entry.name.casefold() for entry in notes.iterdir())

    results: dict[Path, ImportResult] = {}
    digests: dict[Path, str] = {}
    identities: dict[str, set[str]] = defaultdict(set)
    names: dict[str, set[str]] = defaultdict(set)
    for project, match in classified.items():
        if match.status != "new":
            results[project] = ImportResult(match.status, matches=match.matches)
            continue
        digest = file_fingerprint(project)
        digests[project] = digest
        identity = read_project_id(project)
        if identity is None:
            results[project] = ImportResult("ambiguous")
            continue
        identities[identity].add(digest)
        names[_folder_name(project)].add(digest)

    # Resolve all batch conflicts before creating any folders.
    conflicting = {
        digest for group in identities.values() if len(group) > 1 for digest in group
    }
    for project, digest in digests.items():
        if project in results:
            continue
        name = _folder_name(project)
        if digest in conflicting:
            results[project] = ImportResult("ambiguous")
        elif not name or name in occupied or len(names[name]) > 1:
            results[project] = ImportResult("collision")

    imported: dict[str, Path] = {}
    for project, digest in digests.items():
        if project in results:
            continue
        if digest in imported:
            results[project] = ImportResult("identical", matches=(imported[digest],))
            continue
        notes.mkdir(exist_ok=True)
        folder = notes / _folder_name(project)
        destination = folder / project.name
        try:
            folder.mkdir()
        except FileExistsError:
            results[project] = ImportResult("collision")
            continue
        created = False
        try:
            with project.open("rb") as original, destination.open("xb") as copy:
                created = True
                copyfileobj(original, copy)
            if file_fingerprint(destination) != digest:
                raise ValueError(f"Source changed during import: {project}")
        except Exception:
            if created:
                destination.unlink()
            if not any(folder.iterdir()):
                folder.rmdir()
            raise
        imported[digest] = destination
        results[project] = ImportResult("imported", destination)
    return {project: results[project] for project in classified}
