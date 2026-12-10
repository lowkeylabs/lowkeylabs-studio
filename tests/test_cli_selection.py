"""Exercise shared CLI selection with real Notebook files and cache."""

from pathlib import Path

import pytest

from lowkey_studies.cli_selection import resolve_selection
from lowkey_studies.listing_cache import load_listing, save_listing


def test_selection_modes(tmp_path: Path) -> None:
    for name, category in (("a", "Creation"), ("b", "Study")):
        folder = tmp_path / "notebook/notes" / name
        folder.mkdir(parents=True)
        (folder / "index.qmd").write_text(
            f"---\ntitle: {name}\ncategories: [{category}]\n---\n",
            encoding="utf-8",
        )
    paths = (Path("notes/a"), Path("notes/b"))
    save_listing(tmp_path, paths)
    assert tuple(e.path for e in resolve_selection(tmp_path)) == paths
    assert resolve_selection(tmp_path, ids="2")[0].path == paths[1]
    assert resolve_selection(tmp_path, entry=paths[0])[0].path == paths[0]
    assert (
        resolve_selection(tmp_path, expressions=("categories=Study",))[0].path
        == (paths[1])
    )
    assert load_listing(tmp_path) == paths
    with pytest.raises(ValueError, match="one Notebook selection mode"):
        resolve_selection(tmp_path, ids="1", entry=paths[0])
