"""Batch relocation planning acceptance contracts."""

from pathlib import Path

import pytest

from lowkey_studies.batch_move_plan import create_destination, plan_batch_move
from lowkey_studies.move_plan import MovePlan


def add_entry(root: Path, name: str) -> Path:
    folder = root / name
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "index.qmd").write_bytes(b"---\ntitle: Example\n---\nBody\n")
    return folder


@pytest.fixture
def notebook(tmp_path: Path) -> Path:
    root = tmp_path / "notebook"
    add_entry(root, "notes/a")
    add_entry(root, "examples/b")
    (root / "products").mkdir()
    return root


def test_batch(notebook: Path) -> None:
    before = sorted(notebook.rglob("*"))
    plan = plan_batch_move(
        notebook, (Path("notes/a"), Path("examples/b")), Path("products")
    )
    assert plan.moves == (
        MovePlan(Path("examples/b"), Path("products/b")),
        MovePlan(Path("notes/a"), Path("products/a")),
    )
    assert plan.skipped == ()
    assert sorted(notebook.rglob("*")) == before


def test_skip_and_deduplicate(notebook: Path) -> None:
    add_entry(notebook, "products/c")
    plan = plan_batch_move(
        notebook,
        (Path("products/c"), Path("notes/a"), Path("notes/a")),
        Path("products"),
    )
    assert plan.skipped == (Path("products/c"),)
    assert len(plan.moves) == 1


def test_empty(notebook: Path) -> None:
    plan = plan_batch_move(notebook, (), Path("products"))
    assert plan.moves == plan.skipped == ()


def test_root(notebook: Path) -> None:
    plan = plan_batch_move(notebook, (Path("notes/a"),), Path("."))
    assert plan.moves == (MovePlan(Path("notes/a"), Path("a")),)


def test_duplicate_destination(notebook: Path) -> None:
    add_entry(notebook, "examples/a")
    with pytest.raises(ValueError, match="Duplicate destination"):
        plan_batch_move(
            notebook, (Path("notes/a"), Path("examples/a")), Path("products")
        )


def test_overlap(notebook: Path) -> None:
    add_entry(notebook, "notes/a/child")
    with pytest.raises(ValueError, match="Overlapping"):
        plan_batch_move(
            notebook, (Path("notes/a"), Path("notes/a/child")), Path("products")
        )


@pytest.mark.parametrize("parent", ["notes/a", "notes/a/child"])
def test_inside_source(notebook: Path, parent: str) -> None:
    (notebook / parent).mkdir(exist_ok=True)
    with pytest.raises(ValueError, match="inside"):
        plan_batch_move(notebook, (Path("notes/a"),), Path(parent))


@pytest.mark.parametrize("parent", ["../outside", "/outside"])
def test_unsafe_parent(notebook: Path, parent: str) -> None:
    with pytest.raises(ValueError):
        plan_batch_move(notebook, (Path("notes/a"),), Path(parent))


def test_missing_parent(notebook: Path) -> None:
    plan = plan_batch_move(notebook, (Path("notes/a"),), Path("missing"))
    assert plan.directories == (Path("missing"),)
    assert not (notebook / "missing").exists()


@pytest.mark.parametrize("kind", ["directory", "file", "symlink"])
def test_collision(notebook: Path, kind: str) -> None:
    target = notebook / "products/a"
    if kind == "directory":
        target.mkdir()
    elif kind == "file":
        target.write_bytes(b"existing")
    else:
        target.symlink_to(notebook / "missing")
    with pytest.raises(FileExistsError):
        plan_batch_move(
            notebook, (Path("examples/b"), Path("notes/a")), Path("products")
        )
    assert not (notebook / "products/b").exists()
    assert (notebook / "notes/a/index.qmd").is_file()


def test_symlink_parent(notebook: Path) -> None:
    (notebook / "alias").symlink_to(notebook / "products")
    with pytest.raises(ValueError):
        plan_batch_move(notebook, (Path("notes/a"),), Path("alias"))


def test_stale_source(notebook: Path) -> None:
    with pytest.raises(FileNotFoundError):
        plan_batch_move(
            notebook, (Path("notes/a"), Path("notes/missing")), Path("products")
        )


def test_nested_creation(notebook: Path) -> None:
    plan = plan_batch_move(
        notebook, (Path("notes/a"), Path("examples/b")), Path("products/new/deep")
    )
    assert plan.directories == (Path("products/new"), Path("products/new/deep"))
    assert not (notebook / "products/new").exists()
    assert create_destination(notebook, plan) == plan.directories
    assert (notebook / plan.parent).is_dir()
    assert (notebook / "notes/a/index.qmd").is_file()
    assert not (notebook / plan.parent / "a").exists()


def test_empty_missing(notebook: Path) -> None:
    plan = plan_batch_move(notebook, (), Path("new/deep"))
    assert plan.directories == ()
    assert create_destination(notebook, plan) == ()
    assert not (notebook / "new").exists()


@pytest.mark.parametrize("kind", ["file", "symlink"])
def test_blocked_ancestor(notebook: Path, kind: str) -> None:
    blocked = notebook / "blocked"
    if kind == "file":
        blocked.write_bytes(b"file")
    else:
        blocked.symlink_to(notebook / "missing")
    with pytest.raises((ValueError, NotADirectoryError)):
        plan_batch_move(notebook, (Path("notes/a"),), Path("blocked/deep"))


def test_stale_creation(notebook: Path) -> None:
    plan = plan_batch_move(notebook, (Path("notes/a"),), Path("new/deep"))
    (notebook / "new").mkdir()
    with pytest.raises(ValueError, match="changed"):
        create_destination(notebook, plan)
    assert not (notebook / "new/deep").exists()


def test_duplicate_missing(notebook: Path) -> None:
    add_entry(notebook, "examples/a")
    with pytest.raises(ValueError, match="Duplicate"):
        plan_batch_move(
            notebook, (Path("notes/a"), Path("examples/a")), Path("new/deep")
        )
    assert not (notebook / "new").exists()


def test_existing_creation(notebook: Path) -> None:
    plan = plan_batch_move(notebook, (Path("notes/a"),), Path("products"))
    assert create_destination(notebook, plan) == ()
