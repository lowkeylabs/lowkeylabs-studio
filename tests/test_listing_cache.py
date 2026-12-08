from pathlib import Path

import pytest

from lowkey_studies.listing_cache import (
    clear_listing,
    load_listing,
    save_listing,
)


def test_roundtrip(tmp_path: Path) -> None:
    paths = (Path("notes/z"), Path("examples/a"))
    save_listing(tmp_path, paths)
    assert load_listing(tmp_path) == paths
    save_listing(tmp_path, ())
    assert load_listing(tmp_path) == ()


def test_missing_and_clear(tmp_path: Path) -> None:
    assert load_listing(tmp_path) is None
    clear_listing(tmp_path)
    save_listing(tmp_path, (Path("notes/a"),))
    clear_listing(tmp_path)
    assert load_listing(tmp_path) is None


@pytest.mark.parametrize(
    "paths",
    [(Path("."),), (Path("/outside"),), (Path("a/../b"),), (Path("a"), Path("a"))],
)
def test_invalid_paths(tmp_path: Path, paths: tuple[Path, ...]) -> None:
    with pytest.raises(ValueError):
        save_listing(tmp_path, paths)
    assert load_listing(tmp_path) is None


@pytest.mark.parametrize("raw", ["bad json", "{}", "[1]", '["../a"]', '["a","a"]'])
def test_invalid_cache(tmp_path: Path, raw: str) -> None:
    (tmp_path / ".lks-listing.json").write_text(raw, encoding="utf-8")
    with pytest.raises(ValueError):
        load_listing(tmp_path)


def test_symlink(tmp_path: Path) -> None:
    target = tmp_path / "target"
    target.write_text("untouched", encoding="utf-8")
    (tmp_path / ".lks-listing.json").symlink_to(target)
    with pytest.raises(ValueError):
        save_listing(tmp_path, (Path("a"),))
    with pytest.raises(ValueError):
        load_listing(tmp_path)
    with pytest.raises(ValueError):
        clear_listing(tmp_path)
    assert target.read_text(encoding="utf-8") == "untouched"


def test_isolation(tmp_path: Path) -> None:
    other = tmp_path / "other"
    other.mkdir()
    save_listing(tmp_path, (Path("a"),))
    assert load_listing(other) is None
