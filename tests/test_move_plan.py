"""Read-only relocation planning contracts."""

from pathlib import Path

import pytest

from lowkey_studies.move_plan import plan_move, plan_rename


@pytest.fixture
def notebook(tmp_path: Path) -> Path:
    root = tmp_path / "notebook"
    source = root / "notes/example"
    source.mkdir(parents=True)
    (source / "index.qmd").write_text("---\ntitle: Example\n---\nBody\n")
    (source / "asset.bin").write_bytes(b"asset")
    (root / "studies").mkdir()
    return root


def test_move(notebook: Path) -> None:
    plan = plan_move(notebook, Path("notes/example"), Path("studies"))
    assert plan.source == Path("notes/example")
    assert plan.destination == Path("studies/example")
    assert (notebook / plan.source / "asset.bin").read_bytes() == b"asset"
    assert not (notebook / plan.destination).exists()


def test_rename(notebook: Path) -> None:
    plan = plan_rename(notebook, Path("notes/example"), "new-name")
    assert plan.destination == Path("notes/new-name")
    assert (notebook / plan.source / "index.qmd").is_file()
    assert not (notebook / plan.destination).exists()


def test_root_destination(notebook: Path) -> None:
    assert plan_move(notebook, Path("notes/example"), Path(".")).destination == Path(
        "example"
    )


@pytest.mark.parametrize("parent", ["../outside", "/outside", "notes/example"])
def test_invalid_parent(notebook: Path, parent: str) -> None:
    with pytest.raises(ValueError):
        plan_move(notebook, Path("notes/example"), Path(parent))


@pytest.mark.parametrize("name", ["", ".", "..", "a/b", "/outside"])
def test_invalid_name(notebook: Path, name: str) -> None:
    with pytest.raises(ValueError):
        plan_rename(notebook, Path("notes/example"), name)


def test_collision(notebook: Path) -> None:
    (notebook / "studies/example").mkdir()
    with pytest.raises(FileExistsError):
        plan_move(notebook, Path("notes/example"), Path("studies"))


def test_noop(notebook: Path) -> None:
    with pytest.raises(ValueError, match="same"):
        plan_move(notebook, Path("notes/example"), Path("notes"))


def test_missing_parent(notebook: Path) -> None:
    with pytest.raises(FileNotFoundError):
        plan_move(notebook, Path("notes/example"), Path("missing"))


def test_symlink_parent(notebook: Path) -> None:
    (notebook / "alias").symlink_to(notebook / "studies", target_is_directory=True)
    with pytest.raises(ValueError):
        plan_move(notebook, Path("notes/example"), Path("alias"))


def test_dangling_collision(notebook: Path) -> None:
    (notebook / "studies/example").symlink_to(notebook / "missing")
    with pytest.raises(FileExistsError):
        plan_move(notebook, Path("notes/example"), Path("studies"))
