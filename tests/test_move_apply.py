"""Explicit relocation of complete Notebook folders."""

from pathlib import Path

import pytest

from lowkey_studies.move_apply import apply_move
from lowkey_studies.move_plan import MovePlan, plan_move, plan_rename


@pytest.fixture
def root(tmp_path: Path) -> Path:
    root = tmp_path / "notebook"
    source = root / "notes/example"
    source.mkdir(parents=True)
    (source / "index.qmd").write_bytes(b"---\ntitle: Example\n---\nBody\n")
    (source / "asset.xs").write_bytes(b"\x00\xff")
    (source / "nested").mkdir()
    (source / "nested/index.qmd").write_bytes(b"Nested\n")
    (root / "studies").mkdir()
    return root


@pytest.mark.parametrize("rename", [False, True])
def test_apply(root: Path, rename: bool) -> None:
    source = Path("notes/example")
    plan = (
        plan_rename(root, source, "renamed")
        if rename
        else plan_move(root, source, Path("studies"))
    )
    before = {
        p.relative_to(root / source): p.read_bytes()
        for p in (root / source).rglob("*")
        if p.is_file()
    }
    assert apply_move(root, plan) == plan.destination
    assert not (root / source).exists()
    assert {
        p.relative_to(root / plan.destination): p.read_bytes()
        for p in (root / plan.destination).rglob("*")
        if p.is_file()
    } == before


def test_collision(root: Path) -> None:
    plan = plan_move(root, Path("notes/example"), Path("studies"))
    (root / plan.destination).mkdir()
    with pytest.raises(FileExistsError):
        apply_move(root, plan)
    assert (root / plan.source / "index.qmd").is_file()
    assert not list((root / plan.destination).iterdir())


@pytest.mark.parametrize("destination", ["../outside", "notes/example/child", "."])
def test_invalid(root: Path, destination: str) -> None:
    plan = MovePlan(Path("notes/example"), Path(destination))
    with pytest.raises(ValueError):
        apply_move(root, plan)
    assert (root / plan.source / "index.qmd").is_file()


def test_missing_source(root: Path) -> None:
    plan = plan_move(root, Path("notes/example"), Path("studies"))
    (root / plan.source / "index.qmd").unlink()
    with pytest.raises(ValueError):
        apply_move(root, plan)
    assert not (root / plan.destination).exists()


def test_symlink_parent(root: Path) -> None:
    plan = plan_move(root, Path("notes/example"), Path("studies"))
    (root / "studies").rmdir()
    (root / "studies").symlink_to(root / "notes", target_is_directory=True)
    with pytest.raises(ValueError):
        apply_move(root, plan)
    assert (root / plan.source / "index.qmd").is_file()


def test_rename_failure(root: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    plan = plan_move(root, Path("notes/example"), Path("studies"))

    def fail(self: Path, target: Path) -> Path:
        raise OSError("rename failed")

    monkeypatch.setattr(Path, "rename", fail)
    with pytest.raises(OSError, match="rename failed"):
        apply_move(root, plan)
    assert (root / plan.source / "asset.xs").read_bytes() == b"\x00\xff"
    assert not (root / plan.destination).exists()
