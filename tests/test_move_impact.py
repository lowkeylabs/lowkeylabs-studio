"""Read-only relocation impact reporting."""

from pathlib import Path

import pytest

from lowkey_studies.move_impact import inspect_move
from lowkey_studies.move_plan import plan_move


@pytest.fixture
def repository(tmp_path: Path) -> Path:
    root = tmp_path / "notebook"
    source = root / "notes/example"
    source.mkdir(parents=True)
    (root / "studies/deep").mkdir(parents=True)
    (source / "index.qmd").write_text(
        "[asset](photo.png)\n[external](../other/index.qmd)\n"
        "{{< include ../_template.qmd >}}\n",
        encoding="utf-8",
    )
    (source / "photo.png").write_bytes(b"asset")
    (source / "child").mkdir()
    (source / "child/index.qmd").write_text("Child", encoding="utf-8")
    (root / "notes/_metadata.yml").write_text("toc: false", encoding="utf-8")
    (root / "studies/_metadata.yml").write_text("toc: true", encoding="utf-8")
    (tmp_path / "index.qmd").write_text(
        "[example](notebook/notes/example/index.qmd)\n", encoding="utf-8"
    )
    return tmp_path


def test_urls(repository: Path) -> None:
    root = repository / "notebook"
    plan = plan_move(root, Path("notes/example"), Path("studies/deep"))
    report = inspect_move(repository, plan)
    assert len(report.urls) == 2
    assert report.urls[0].before == "/notebook/notes/example/child/index.html"
    assert report.urls[0].after == "/notebook/studies/deep/example/child/index.html"


def test_links(repository: Path) -> None:
    root = repository / "notebook"
    plan = plan_move(root, Path("notes/example"), Path("studies/deep"))
    report = inspect_move(repository, plan)
    assert {hint.kind for hint in report.references} == {"incoming", "outgoing"}
    assert {hint.target for hint in report.references} == {
        "notebook/notes/example/index.qmd",
        "../other/index.qmd",
        "../_template.qmd",
    }


def test_metadata(repository: Path) -> None:
    root = repository / "notebook"
    plan = plan_move(root, Path("notes/example"), Path("studies/deep"))
    report = inspect_move(repository, plan)
    assert report.metadata_before == (Path("notebook/notes/_metadata.yml"),)
    assert report.metadata_after == (Path("notebook/studies/_metadata.yml"),)


def test_read_only(repository: Path) -> None:
    root = repository / "notebook"
    plan = plan_move(root, Path("notes/example"), Path("studies/deep"))
    before = {p: p.read_bytes() for p in repository.rglob("*") if p.is_file()}
    inspect_move(repository, plan)
    assert before == {p: p.read_bytes() for p in repository.rglob("*") if p.is_file()}
    assert not (root / plan.destination).exists()


def test_generated_output_ignored(repository: Path) -> None:
    root = repository / "notebook"
    (repository / "docs").mkdir()
    (repository / "docs/index.qmd").write_text(
        "[example](/notebook/notes/example/index.html)", encoding="utf-8"
    )
    plan = plan_move(root, Path("notes/example"), Path("studies/deep"))
    assert all(
        hint.path != Path("docs/index.qmd")
        for hint in inspect_move(repository, plan).references
    )
