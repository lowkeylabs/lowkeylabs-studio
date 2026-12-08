"""Category inventory contracts independent of authored content."""

from pathlib import Path

import pytest

from lowkey_studies.categories import CategoryCount, list_categories


def _entry(root: Path, name: str, yaml: str) -> None:
    folder = root / name
    folder.mkdir(parents=True)
    (folder / "index.qmd").write_text(f"---\n{yaml}\n---\n", encoding="utf-8")


def test_counts(tmp_path: Path) -> None:
    _entry(tmp_path, "a/deep", "categories: [UV, uv, Copper, Straße]")
    _entry(tmp_path, "z", "Categories: [uv, STRASSE, Laser]")
    assert list_categories(tmp_path) == (
        CategoryCount("Copper", 1),
        CategoryCount("Laser", 1),
        CategoryCount("Straße", 2),
        CategoryCount("UV", 2),
    )


def test_filtered(tmp_path: Path) -> None:
    _entry(tmp_path, "equipment/a", "categories: [UV, Equipment]")
    _entry(tmp_path, "notes/b", "categories: [UV, Copper]")
    assert list_categories(tmp_path, "group=notes", "categories=UV") == (
        CategoryCount("Copper", 1),
        CategoryCount("UV", 1),
    )


@pytest.mark.parametrize("yaml", ["title: Note", "categories:", "categories: []"])
def test_optional(tmp_path: Path, yaml: str) -> None:
    _entry(tmp_path, "a", yaml)
    assert list_categories(tmp_path) == ()


def test_scalar_and_mixed(tmp_path: Path) -> None:
    _entry(tmp_path, "a", "categories: UV")
    _entry(tmp_path, "b", 'categories: [uv, 42, null, "", "  ", [nested]]')
    assert list_categories(tmp_path) == (CategoryCount("UV", 2),)


def test_ambiguous(tmp_path: Path) -> None:
    _entry(tmp_path, "a", "categories: [UV]\nCategories: [Copper]")
    with pytest.raises(ValueError, match="Ambiguous"):
        list_categories(tmp_path)


def test_empty(tmp_path: Path) -> None:
    assert list_categories(tmp_path) == ()


def test_invalid_filter(tmp_path: Path) -> None:
    with pytest.raises(ValueError, match="column"):
        list_categories(tmp_path, "categories=UV, Copper")


def test_preserves_bytes(tmp_path: Path) -> None:
    _entry(tmp_path, "a", "categories: [UV, uv]")
    document = tmp_path / "a" / "index.qmd"
    before = document.read_bytes()
    list_categories(tmp_path)
    assert document.read_bytes() == before
