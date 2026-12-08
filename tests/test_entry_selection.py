"""Canonical entry selection in isolated Notebook collections."""

from pathlib import Path

import pytest

from lowkey_studies.notebook import select_entry


def test_select_nested(tmp_path: Path) -> None:
    folder = tmp_path / "custom/deep/entry"
    folder.mkdir(parents=True)
    document = folder / "index.qmd"
    source = b"---\ntitle: Selected\n---\nBody\n"
    document.write_bytes(source)
    (tmp_path / "index.qmd").write_text("Landing", encoding="utf-8")
    entry = select_entry(tmp_path, Path("custom/deep/entry"))
    assert entry.path == Path("custom/deep/entry")
    assert entry.title == "Selected"
    assert document.read_bytes() == source


@pytest.mark.parametrize("selection", [".", "../outside", "notes/../entry", "/tmp"])
def test_reject_unsafe(tmp_path: Path, selection: str) -> None:
    with pytest.raises(ValueError):
        select_entry(tmp_path, Path(selection))


def test_missing_document(tmp_path: Path) -> None:
    (tmp_path / "notes").mkdir()
    with pytest.raises(ValueError):
        select_entry(tmp_path, Path("notes"))


def test_symlink_directory(tmp_path: Path) -> None:
    folder = tmp_path / "real"
    folder.mkdir()
    (folder / "index.qmd").write_text("Body", encoding="utf-8")
    (tmp_path / "alias").symlink_to(folder, target_is_directory=True)
    with pytest.raises(ValueError):
        select_entry(tmp_path, Path("alias"))


def test_symlink_document(tmp_path: Path) -> None:
    folder = tmp_path / "entry"
    folder.mkdir()
    target = tmp_path / "target.qmd"
    target.write_text("Body", encoding="utf-8")
    (folder / "index.qmd").symlink_to(target)
    with pytest.raises(ValueError):
        select_entry(tmp_path, Path("entry"))
