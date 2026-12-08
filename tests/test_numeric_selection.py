from pathlib import Path

import pytest

from lowkey_studies.listing_cache import save_listing
from lowkey_studies.numeric_selection import parse_ids, select_ids


@pytest.mark.parametrize(
    ("expression", "expected"),
    [
        ("3", (3,)),
        ("2,4,7", (2, 4, 7)),
        ("5-8", (5, 6, 7, 8)),
        ("7,2-4,3", (2, 3, 4, 7)),
    ],
)
def test_parse(expression: str, expected: tuple[int, ...]) -> None:
    assert parse_ids(expression, 8) == expected


@pytest.mark.parametrize(
    "expression",
    [
        "",
        "0",
        "-1",
        "1,",
        "1,,2",
        "2-1",
        "9",
        "1-9",
        "1, 2",
        "a",
        "01",
        "1-2-3",
        "１",
    ],
)
def test_invalid(expression: str) -> None:
    with pytest.raises(ValueError):
        parse_ids(expression, 8)


def test_empty_listing() -> None:
    with pytest.raises(ValueError):
        parse_ids("1", 0)


def test_cached_order_and_new_entry(tmp_path: Path) -> None:
    notebook = tmp_path / "notebook"
    for name in ("z", "b", "a"):
        folder = notebook / name
        folder.mkdir(parents=True)
        (folder / "index.qmd").write_text(f"---\ntitle: {name}\n---\n")
    save_listing(tmp_path, (Path("z"), Path("b")))
    assert tuple(e.path for e in select_ids(tmp_path, "1")) == (Path("z"),)
    assert tuple(e.path for e in select_ids(tmp_path, "1-2")) == (
        Path("b"),
        Path("z"),
    )


def test_missing_cache(tmp_path: Path) -> None:
    with pytest.raises(ValueError, match="listing"):
        select_ids(tmp_path, "1")


def test_stale_path(tmp_path: Path) -> None:
    (tmp_path / "notebook").mkdir()
    save_listing(tmp_path, (Path("missing"),))
    with pytest.raises(ValueError, match="Stale"):
        select_ids(tmp_path, "1")
