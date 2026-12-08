"""Batch impact acceptance contracts."""

from pathlib import Path

import pytest

from lowkey_studies.batch_move_plan import plan_batch_move
from lowkey_studies.move_impact import inspect_batch_move


@pytest.fixture
def repository(tmp_path: Path) -> Path:
    for name in ("notes/a", "notes/b", "examples/c"):
        folder = tmp_path / "notebook" / name
        folder.mkdir(parents=True)
        (folder / "index.qmd").write_text("Body\n")
    return tmp_path


def test_batch_links(repository: Path) -> None:
    root = repository / "notebook"
    (root / "notes/a/index.qmd").write_text(
        "[stable](../b/index.qmd)\n[changed](../../examples/c/index.qmd)\n"
    )
    (repository / "index.qmd").write_text("[incoming](notebook/notes/a/index.qmd)")
    plan = plan_batch_move(
        root, (Path("notes/a"), Path("notes/b"), Path("examples/c")), Path("products")
    )
    before = {p: p.read_bytes() for p in repository.rglob("*") if p.is_file()}
    report = inspect_batch_move(repository, plan)
    assert len(report.urls) == 3
    assert {(h.kind, h.target) for h in report.references} == {
        ("incoming", "notebook/notes/a/index.qmd"),
        ("outgoing", "../../examples/c/index.qmd"),
    }
    assert report.directories == (Path("products"),)
    assert before == {p: p.read_bytes() for p in repository.rglob("*") if p.is_file()}
    assert not (root / "products").exists()


def test_metadata(repository: Path) -> None:
    root = repository / "notebook"
    (root / "notes/_metadata.yml").write_text("toc: true")
    (root / "_metadata.yml").write_text("toc: false")
    plan = plan_batch_move(root, (Path("notes/a"),), Path("new/deep"))
    report = inspect_batch_move(repository, plan)
    assert report.metadata[0].before == (
        Path("notebook/_metadata.yml"),
        Path("notebook/notes/_metadata.yml"),
    )
    assert report.metadata[0].after == (Path("notebook/_metadata.yml"),)


def test_stale(repository: Path) -> None:
    root = repository / "notebook"
    plan = plan_batch_move(root, (Path("notes/a"),), Path("new"))
    (root / "new").mkdir()
    with pytest.raises(ValueError, match="changed"):
        inspect_batch_move(repository, plan)


def test_empty(repository: Path) -> None:
    plan = plan_batch_move(repository / "notebook", (), Path("new"))
    report = inspect_batch_move(repository, plan)
    assert (
        report.urls == report.references == report.metadata == report.directories == ()
    )
