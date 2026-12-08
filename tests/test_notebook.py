"""Read-only recursive Notebook discovery contracts."""

from pathlib import Path

import pytest

from lowkey_studies.notebook import list_entries


def test_recursive_listing(tmp_path: Path) -> None:
    root = tmp_path / "notebook"
    documents = {
        "index.qmd": "Landing",
        "arbitrary/index.qmd": "First",
        "arbitrary/deep/child/index.qmd": "Nested",
        "notes/z/index.qmd": "Last",
        "notes/_index.qmd": "Template",
        "notes/z/results.qmd": "Results",
    }
    for name, title in documents.items():
        document = root / name
        document.parent.mkdir(parents=True, exist_ok=True)
        document.write_text(f"---\ntitle: {title}\n---\n", encoding="utf-8")
    (root / "empty").mkdir()
    before = {p: p.read_bytes() for p in root.rglob("*.qmd")}
    entries = list_entries(root)
    assert [(e.path.as_posix(), e.title) for e in entries] == [
        ("arbitrary", "First"),
        ("arbitrary/deep/child", "Nested"),
        ("notes/z", "Last"),
    ]
    assert {p: p.read_bytes() for p in root.rglob("*.qmd")} == before


def test_missing_metadata_and_symlinks(tmp_path: Path) -> None:
    root = tmp_path / "notebook"
    entry = root / "untitled"
    entry.mkdir(parents=True)
    (entry / "index.qmd").write_text("Narrative", encoding="utf-8")
    (root / "alias").symlink_to(entry, target_is_directory=True)
    (root / "linked").mkdir()
    (root / "linked/index.qmd").symlink_to(entry / "index.qmd")
    (root / "not-a-file/index.qmd").mkdir(parents=True)
    entries = list_entries(root)
    assert [(e.path.as_posix(), e.title) for e in entries] == [("untitled", "untitled")]


def test_empty_and_missing_root(tmp_path: Path) -> None:
    with pytest.raises(FileNotFoundError):
        list_entries(tmp_path / "missing")
    assert list_entries(tmp_path) == ()


def test_invalid_yaml(tmp_path: Path) -> None:
    entry = tmp_path / "bad"
    entry.mkdir()
    (entry / "index.qmd").write_text("---\ntitle: [\n---\n", encoding="utf-8")
    with pytest.raises(ValueError, match="Invalid YAML"):
        list_entries(tmp_path)
