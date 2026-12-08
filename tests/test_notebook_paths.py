"""Regression coverage for repository-level grouped maintenance."""

import json
from pathlib import Path
from zipfile import ZipFile

from lowkey_studies.importing import import_projects
from lowkey_studies.initialization import initialize_studies
from lowkey_studies.matching import match_projects


def test_import_initialize_and_match_after_curation(tmp_path: Path) -> None:
    root = tmp_path / "notebook"
    root.mkdir()
    source = tmp_path / "local-projects/sample.xs"
    source.parent.mkdir()
    with ZipFile(source, "w") as archive:
        archive.writestr("project.json", json.dumps({"projectId": "sample"}))
    result = import_projects(tmp_path)[source]
    destination = root / "notes/sample/sample.xs"
    assert result.destination == destination
    assert destination.read_bytes() == source.read_bytes()
    document = destination.parent / "index.qmd"
    assert initialize_studies(tmp_path) == (document,)
    original = document.read_bytes()
    group = root / "fabrications"
    group.mkdir()
    destination.parent.rename(group / "sample")
    moved = group / "sample/sample.xs"
    assert match_projects(tmp_path) == {source: (moved,)}
    assert import_projects(tmp_path)[source].status == "identical"
    assert initialize_studies(tmp_path) == ()
    assert moved.with_name("index.qmd").read_bytes() == original
    assert not (tmp_path / "studies").exists()
