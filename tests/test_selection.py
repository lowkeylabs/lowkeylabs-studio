from pathlib import Path

import pytest

from lowkey_studies.selection import select_entries


@pytest.fixture
def notebook(tmp_path: Path) -> Path:
    root = tmp_path / "notebook"
    for name, category in (("notes/a", "UV"), ("examples/b", "UV"), ("notes/c", "CO2")):
        folder = root / name
        folder.mkdir(parents=True)
        (folder / "index.qmd").write_text(
            f"---\ntitle: {folder.name}\ncategories: [{category}]\n---\n",
            encoding="utf-8",
        )
    return root


def test_paths(notebook: Path) -> None:
    result = select_entries(notebook, paths=(Path("notes/a"), Path("examples/b")))
    assert tuple(item.path for item in result) == (Path("examples/b"), Path("notes/a"))


def test_duplicate_paths(notebook: Path) -> None:
    result = select_entries(notebook, paths=(Path("notes/a"), Path("notes/a")))
    assert len(result) == 1


def test_filters(notebook: Path) -> None:
    result = select_entries(notebook, expressions=("categories=UV", "group=notes"))
    assert tuple(item.path for item in result) == (Path("notes/a"),)


def test_no_matches(notebook: Path) -> None:
    assert select_entries(notebook, expressions=("categories=missing",)) == ()


def test_no_selection(notebook: Path) -> None:
    with pytest.raises(ValueError):
        select_entries(notebook)


def test_mixed_selection(notebook: Path) -> None:
    with pytest.raises(ValueError):
        select_entries(notebook, paths=(Path("notes/a"),), expressions=("group=notes",))


def test_invalid_path(notebook: Path) -> None:
    with pytest.raises((OSError, ValueError)):
        select_entries(notebook, paths=(Path("notes/a"), Path("missing")))


def test_invalid_filter(notebook: Path) -> None:
    with pytest.raises(ValueError):
        select_entries(notebook, expressions=("categories=",))


def test_read_only(notebook: Path) -> None:
    before = {p: p.read_bytes() for p in notebook.rglob("*.qmd")}
    select_entries(notebook, expressions=("categories=UV",))
    assert {p: p.read_bytes() for p in notebook.rglob("*.qmd")} == before
