"""Read-only exact-content matching contracts."""

from pathlib import Path

from lowkey_studies.matching import match_projects


def _file(path: Path, content: bytes) -> Path:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(content)
    return path


def test_matches_across_names_and_studies(tmp_path: Path) -> None:
    source = _file(tmp_path / "local-projects" / "original.xs", b"same")
    first = _file(tmp_path / "notebook/notes" / "renamed" / "other.xs", b"same")
    second = _file(tmp_path / "notebook/notes" / "another" / "copy.xs", b"same")
    _file(first.parent / "unrelated.xs", b"different")
    assert match_projects(tmp_path) == {source: (second, first)}


def test_same_name_different_bytes(tmp_path: Path) -> None:
    source = _file(tmp_path / "local-projects" / "sample.xs", b"new")
    _file(tmp_path / "notebook/notes" / "sample" / "sample.xs", b"old")
    assert match_projects(tmp_path) == {source: ()}


def test_empty_collection(tmp_path: Path) -> None:
    (tmp_path / "notebook/notes").mkdir(parents=True)
    source = _file(tmp_path / "local-projects" / "sample.xs", b"new")
    assert match_projects(tmp_path) == {source: ()}


def test_absent_intake(tmp_path: Path) -> None:
    (tmp_path / "notebook/notes").mkdir(parents=True)
    assert match_projects(tmp_path) == {}
    assert not (tmp_path / "local-projects").exists()


def test_explicit_source_and_read_only(tmp_path: Path) -> None:
    root = tmp_path / "repo"
    curated = _file(root / "notebook/notes" / "sample" / "a.xs", b"same")
    source = _file(tmp_path / "external" / "a.XS", b"same")
    other = _file(source.parent / "z.xs", b"different")
    _file(source.parent / "ignored.txt", b"same")
    before = {p: p.read_bytes() for p in tmp_path.rglob("*") if p.is_file()}
    result = match_projects(root, source.parent)
    assert result == {source: (curated,), other: ()}
    assert tuple(result) == (source, other)
    assert match_projects(root, source) == {source: (curated,)}
    assert {p: p.read_bytes() for p in tmp_path.rglob("*") if p.is_file()} == before
