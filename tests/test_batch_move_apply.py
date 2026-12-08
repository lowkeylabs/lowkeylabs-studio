"""Batch application and controlled filesystem failures."""

from pathlib import Path

import pytest

from lowkey_studies.batch_move_apply import BatchMoveError, apply_batch_move
from lowkey_studies.batch_move_plan import plan_batch_move


@pytest.fixture
def root(tmp_path: Path) -> Path:
    for name in ("notes/a", "examples/b", "notes/c"):
        folder = tmp_path / name
        folder.mkdir(parents=True)
        (folder / "index.qmd").write_bytes(b"---\ntitle: Test\n---\nBody\n")
        (folder / "asset.bin").write_bytes(b"\x00\xff")
    return tmp_path


def test_success(root: Path) -> None:
    plan = plan_batch_move(
        root, (Path("notes/a"), Path("examples/b")), Path("products/deep")
    )
    result = apply_batch_move(root, plan)
    assert result.completed == plan.moves
    assert result.directories == plan.directories
    for move in plan.moves:
        assert not (root / move.source).exists()
        assert (root / move.destination / "asset.bin").read_bytes() == b"\x00\xff"
        assert (root / move.destination / "index.qmd").read_bytes() == (
            b"---\ntitle: Test\n---\nBody\n"
        )
    assert (root / "notes/c/index.qmd").is_file()


def test_stale(root: Path) -> None:
    plan = plan_batch_move(root, (Path("notes/a"),), Path("products"))
    (root / "products").mkdir()
    with pytest.raises(ValueError):
        apply_batch_move(root, plan)
    assert (root / "notes/a/index.qmd").is_file()
    assert not (root / "products/a").exists()


def test_empty(root: Path) -> None:
    plan = plan_batch_move(root, (), Path("products"))
    result = apply_batch_move(root, plan)
    assert not result.completed
    assert not result.directories
    assert not (root / "products").exists()


def test_skipped(root: Path) -> None:
    plan = plan_batch_move(root, (Path("notes/a"),), Path("notes"))
    result = apply_batch_move(root, plan)
    assert result.skipped == plan.skipped
    assert not result.completed


def test_partial_rename(root: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    plan = plan_batch_move(
        root, (Path("notes/a"), Path("examples/b"), Path("notes/c")), Path("products")
    )
    rename = Path.rename

    def fail(self: Path, target: Path) -> Path:
        if self == root / plan.moves[1].source:
            raise OSError("rename failed")
        return rename(self, target)

    monkeypatch.setattr(Path, "rename", fail)
    with pytest.raises(BatchMoveError, match="rename failed") as caught:
        apply_batch_move(root, plan)
    assert caught.value.result.completed == plan.moves[:1]
    assert caught.value.pending == plan.moves[1:]
    assert caught.value.result.directories == plan.directories
    assert (root / plan.moves[0].destination / "asset.bin").is_file()
    for move in plan.moves[1:]:
        assert (root / move.source / "asset.bin").is_file()
        assert not (root / move.destination).exists()


def test_partial_mkdir(root: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    plan = plan_batch_move(root, (Path("notes/a"),), Path("products/deep"))
    mkdir = Path.mkdir

    def fail(
        self: Path, mode: int = 0o777, parents: bool = False, exist_ok: bool = False
    ) -> None:
        if self == root / "products/deep":
            raise OSError("mkdir failed")
        mkdir(self, mode, parents, exist_ok)

    monkeypatch.setattr(Path, "mkdir", fail)
    with pytest.raises(BatchMoveError, match="mkdir failed") as caught:
        apply_batch_move(root, plan)
    assert caught.value.result.directories == (Path("products"),)
    assert not caught.value.result.completed
    assert caught.value.pending == plan.moves
    assert (root / "notes/a/index.qmd").is_file()
    assert not (root / "products/deep").exists()
