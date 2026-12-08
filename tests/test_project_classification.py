"""Read-only classification of selected intake projects."""

import json
from pathlib import Path
from zipfile import ZipFile

import pytest

from lowkey_studies.matching import classify_projects


def _xs(path: Path, identity: str | None, revision: str) -> Path:
    path.parent.mkdir(parents=True, exist_ok=True)
    with ZipFile(path, "w") as archive:
        archive.writestr("project.json", json.dumps({"projectId": identity}))
        archive.writestr("revision.txt", revision)
    return path


def test_changed_renamed_project(tmp_path: Path) -> None:
    old = _xs(tmp_path / "notebook/notes/renamed/old.xs", "a", "old")
    new = _xs(tmp_path / "local-projects/new.xs", "a", "new")
    result = classify_projects(tmp_path)[new]
    assert result.status == "changed"
    assert result.matches == (old,)


def test_exact_match_takes_precedence(tmp_path: Path) -> None:
    old = _xs(tmp_path / "notebook/notes/a/old.xs", "a", "old")
    _xs(tmp_path / "notebook/notes/b/other.xs", "a", "other")
    new = tmp_path / "local-projects/new.xs"
    new.parent.mkdir()
    new.write_bytes(old.read_bytes())
    result = classify_projects(tmp_path)[new]
    assert result.status == "identical"
    assert result.matches == (old,)


def test_multiple_identity_matches(tmp_path: Path) -> None:
    b = _xs(tmp_path / "notebook/notes/b/b.xs", "a", "b")
    a = _xs(tmp_path / "notebook/notes/a/a.xs", "a", "a")
    new = _xs(tmp_path / "local-projects/new.xs", "a", "new")
    result = classify_projects(tmp_path)[new]
    assert result.status == "ambiguous"
    assert result.matches == (a, b)


@pytest.mark.parametrize("identity", ["different", None])
def test_filename_only_requires_review(tmp_path: Path, identity: str | None) -> None:
    old = _xs(tmp_path / "notebook/notes/a/sample.xs", "a", "old")
    new = _xs(tmp_path / "local-projects/sample.xs", identity, "new")
    result = classify_projects(tmp_path)[new]
    assert result.status == "ambiguous"
    assert result.matches == (old,)


def test_unrepresented_project(tmp_path: Path) -> None:
    _xs(tmp_path / "notebook/notes/a/old.xs", "a", "old")
    new = _xs(tmp_path / "local-projects/new.xs", "b", "new")
    before = {p: p.read_bytes() for p in tmp_path.rglob("*") if p.is_file()}
    result = classify_projects(tmp_path)[new]
    assert result.status == "new"
    assert result.matches == ()
    assert {p: p.read_bytes() for p in tmp_path.rglob("*") if p.is_file()} == before


def test_missing_id_is_not_proof_of_new_project(tmp_path: Path) -> None:
    _xs(tmp_path / "notebook/notes/a/old.xs", "a", "old")
    new = _xs(tmp_path / "local-projects/new.xs", None, "new")
    result = classify_projects(tmp_path)[new]
    assert result.status == "ambiguous"
    assert result.matches == ()


def test_malformed_unmatched_source_fails_closed(tmp_path: Path) -> None:
    (tmp_path / "notebook/notes").mkdir(parents=True)
    new = tmp_path / "local-projects/new.xs"
    new.parent.mkdir()
    new.write_bytes(b"invalid")
    with pytest.raises(ValueError):
        classify_projects(tmp_path)


def test_absent_optional_intake(tmp_path: Path) -> None:
    (tmp_path / "notebook/notes").mkdir(parents=True)
    assert classify_projects(tmp_path) == {}
