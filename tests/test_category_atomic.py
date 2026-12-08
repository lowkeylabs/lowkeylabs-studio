"""Atomic category application and failure cleanup."""

from pathlib import Path
from stat import S_IMODE

import pytest

from lowkey_studies.category_apply import apply_categories
from lowkey_studies.category_preview import preview_categories


@pytest.fixture
def document(tmp_path: Path) -> Path:
    path = tmp_path / "notebook/notes/example/index.qmd"
    path.parent.mkdir(parents=True)
    path.write_bytes(b"---\ncategories: [UV]\n---\nBody\n")
    return path


def test_replacement_preserves_mode(tmp_path: Path, document: Path) -> None:
    document.chmod(0o640)
    inode = document.stat().st_ino
    plan = preview_categories(tmp_path, ("UV",), "Laser")
    assert apply_categories(tmp_path, plan) == 1
    assert document.read_bytes() == plan.changes[0].after
    assert S_IMODE(document.stat().st_mode) == 0o640
    assert document.stat().st_ino != inode
    assert list(document.parent.iterdir()) == [document]


def test_failed_replace_preserves_original(
    tmp_path: Path, document: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    plan = preview_categories(tmp_path, ("UV",), "Laser")
    before = document.read_bytes()

    def fail_replace(self: Path, target: Path) -> Path:
        assert self.parent == document.parent
        assert target == document
        raise OSError("replacement failed")

    monkeypatch.setattr(Path, "replace", fail_replace)
    with pytest.raises(OSError, match="replacement failed"):
        apply_categories(tmp_path, plan)
    assert document.read_bytes() == before
    assert list(document.parent.iterdir()) == [document]


def test_failed_chmod_cleans_temporary_file(
    tmp_path: Path, document: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    plan = preview_categories(tmp_path, ("UV",), "Laser")
    before = document.read_bytes()

    def fail_chmod(self: Path, mode: int) -> None:
        raise OSError("chmod failed")

    monkeypatch.setattr(Path, "chmod", fail_chmod)
    with pytest.raises(OSError, match="chmod failed"):
        apply_categories(tmp_path, plan)
    assert document.read_bytes() == before
    assert list(document.parent.iterdir()) == [document]
