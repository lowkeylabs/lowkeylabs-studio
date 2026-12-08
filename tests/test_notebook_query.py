"""Notebook query contracts independent of authored content."""

from pathlib import Path

import pytest

from lowkey_studies.notebook import query_entries
from lowkey_studies.selectors import SelectorSyntaxError


def test_query(tmp_path: Path) -> None:
    for name, metadata in (
        ("examples/a", "title: Airbrush\ncategories: [UV, Copper]\nGroup: notes"),
        ("notes/b", "title: Copper\ncategories: [UV]"),
        ("arbitrary/deep/c", "title: Other\ncategories: [Copper]"),
    ):
        document = tmp_path / name / "index.qmd"
        document.parent.mkdir(parents=True)
        document.write_text(f"---\n{metadata}\n---\n", encoding="utf-8")
    before = {p: p.read_bytes() for p in tmp_path.rglob("*.qmd")}
    entries = query_entries(tmp_path, "categories=uv", "group=EXAMPLES")
    assert [entry.path.as_posix() for entry in entries] == ["examples/a"]
    assert entries[0].metadata["Group"] == "notes"
    assert len(query_entries(tmp_path, "title contains (brush) or group=notes")) == 2
    assert len(query_entries(tmp_path)) == 3
    assert query_entries(tmp_path, "group=missing") == ()
    assert {p: p.read_bytes() for p in tmp_path.rglob("*.qmd")} == before


def test_invalid_query_on_empty_collection(tmp_path: Path) -> None:
    with pytest.raises(SelectorSyntaxError):
        query_entries(tmp_path, "tools=UV, MOPA")
