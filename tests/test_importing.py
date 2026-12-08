"""Contracts for explicit, non-overwriting native project import."""

import json
from pathlib import Path
from zipfile import ZipFile

import pytest

from lowkey_studies.importing import import_projects


def _xs(path: Path, identity: str | None, revision: str = "one") -> Path:
    path.parent.mkdir(parents=True, exist_ok=True)
    with ZipFile(path, "w") as archive:
        archive.writestr("project.json", json.dumps({"projectId": identity}))
        archive.writestr("revision.txt", revision)
    return path


def _snapshot(root: Path) -> dict[Path, bytes]:
    return {p: p.read_bytes() for p in root.rglob("*") if p.is_file()}


def test_import_and_repeat(tmp_path: Path) -> None:
    (tmp_path / "notebook/notes").mkdir(parents=True)
    source = _xs(tmp_path / "local-projects/Ornament By.XS", "a")
    destination = tmp_path / "notebook/notes/ornament_by/Ornament By.XS"
    result = import_projects(tmp_path)[source]
    assert result.status == "imported"
    assert result.destination == destination
    assert destination.read_bytes() == source.read_bytes()
    assert list(destination.parent.iterdir()) == [destination]
    before = _snapshot(tmp_path)
    assert import_projects(tmp_path)[source].status == "identical"
    assert _snapshot(tmp_path) == before


def test_existing_copy_in_renamed_study(tmp_path: Path) -> None:
    old = _xs(tmp_path / "notebook/notes/renamed/other.xs", "a")
    source = tmp_path / "local-projects/new.xs"
    source.parent.mkdir()
    source.write_bytes(old.read_bytes())
    before = _snapshot(tmp_path)
    assert import_projects(tmp_path)[source].status == "identical"
    assert _snapshot(tmp_path) == before
    assert list((tmp_path / "notebook/notes").iterdir()) == [old.parent]


@pytest.mark.parametrize("identity,status", [("a", "changed"), (None, "ambiguous")])
def test_review_required(tmp_path: Path, identity: str | None, status: str) -> None:
    _xs(tmp_path / "notebook/notes/old/old.xs", "a")
    source = _xs(tmp_path / "local-projects/new.xs", identity, "two")
    before = _snapshot(tmp_path)
    assert import_projects(tmp_path)[source].status == status
    assert _snapshot(tmp_path) == before
    assert not (tmp_path / "notebook/notes/new").exists()


@pytest.mark.parametrize("kind", ["directory", "file", "symlink", "case"])
def test_destination_collision(tmp_path: Path, kind: str) -> None:
    studies = tmp_path / "notebook/notes"
    studies.mkdir(parents=True)
    target = studies / "sample"
    if kind == "directory":
        target.mkdir()
        (target / "index.qmd").write_text("Keep me", encoding="utf-8")
    elif kind == "file":
        target.write_bytes(b"keep")
    elif kind == "symlink":
        target.symlink_to(tmp_path / "absent", target_is_directory=True)
    else:
        (studies / "Sample").mkdir()
    source = _xs(tmp_path / "local-projects/sample.xs", "a")
    before = _snapshot(tmp_path)
    assert import_projects(tmp_path)[source].status == "collision"
    assert _snapshot(tmp_path) == before
    assert not (target / "sample.xs").exists()


def test_explicit_source_only(tmp_path: Path) -> None:
    root = tmp_path / "repo"
    (root / "notebook/notes").mkdir(parents=True)
    _xs(root / "local-projects/ignored.xs", "ignored")
    source = _xs(tmp_path / "external/Selected.xs", "selected")
    result = import_projects(root, source)
    assert tuple(result) == (source,)
    assert result[source].status == "imported"
    assert not (root / "notebook/notes/ignored").exists()


def test_absent_default(tmp_path: Path) -> None:
    (tmp_path / "notebook/notes").mkdir(parents=True)
    assert import_projects(tmp_path) == {}
    assert not (tmp_path / "local-projects").exists()


def test_duplicate_intake_content(tmp_path: Path) -> None:
    (tmp_path / "notebook/notes").mkdir(parents=True)
    first = _xs(tmp_path / "local-projects/a.xs", "a")
    second = first.with_name("b.xs")
    second.write_bytes(first.read_bytes())
    result = import_projects(tmp_path)
    assert tuple(result) == (first, second)
    assert result[first].status == "imported"
    assert result[second].status == "identical"
    assert len(list((tmp_path / "notebook/notes").iterdir())) == 1


def test_conflicting_intake_versions(tmp_path: Path) -> None:
    (tmp_path / "notebook/notes").mkdir(parents=True)
    first = _xs(tmp_path / "local-projects/a.xs", "a")
    second = _xs(tmp_path / "local-projects/b.xs", "a", "two")
    result = import_projects(tmp_path)
    assert result[first].status == "ambiguous"
    assert result[second].status == "ambiguous"
    assert not list((tmp_path / "notebook/notes").iterdir())


def test_normalized_name_collision_in_batch(tmp_path: Path) -> None:
    (tmp_path / "notebook/notes").mkdir(parents=True)
    first = _xs(tmp_path / "local-projects/A B.xs", "a")
    second = _xs(tmp_path / "local-projects/a_b.xs", "b")
    result = import_projects(tmp_path)
    assert result[first].status == "collision"
    assert result[second].status == "collision"
    assert not list((tmp_path / "notebook/notes").iterdir())


def test_malformed_batch_preflight(tmp_path: Path) -> None:
    (tmp_path / "notebook/notes").mkdir(parents=True)
    source = _xs(tmp_path / "local-projects/a.xs", "a")
    source.with_name("z.xs").write_bytes(b"invalid")
    before = _snapshot(tmp_path)
    with pytest.raises(ValueError):
        import_projects(tmp_path)
    assert _snapshot(tmp_path) == before
    assert not list((tmp_path / "notebook/notes").iterdir())
