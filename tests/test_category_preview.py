"""Read-only planning against isolated repositories."""

from pathlib import Path

import pytest

from lowkey_studies.category_preview import preview_categories


def test_preview(tmp_path: Path) -> None:
    entry = tmp_path / "notebook" / "arbitrary" / "deep" / "index.qmd"
    entry.parent.mkdir(parents=True)
    source = b'---\ncategories: ["UV", "Copper"]\n---\nBody\n'
    entry.write_bytes(source)
    listing = tmp_path / "research.qmd"
    listing.write_text("---\nlisting:\n  include:\n    categories: [UV]\n---\n")
    inherited = tmp_path / "notebook" / "_metadata.yml"
    inherited.write_text("categories: [UV]\n")
    generated = tmp_path / "docs"
    generated.mkdir()
    (generated / "index.qmd").write_text("UV")
    plan = preview_categories(tmp_path, ("uv",), "UV Laser")
    assert len(plan.changes) == 1
    change = plan.changes[0]
    assert change.path == entry.relative_to(tmp_path)
    assert change.before == source
    assert b'"UV Laser"' in change.after
    assert change.after.endswith(b"---\nBody\n")
    assert entry.read_bytes() == source
    paths = {reference.path for reference in plan.references}
    assert listing.relative_to(tmp_path) in paths
    assert inherited.relative_to(tmp_path) in paths
    assert Path("docs/index.qmd") not in paths


def test_empty(tmp_path: Path) -> None:
    (tmp_path / "notebook").mkdir()
    assert not preview_categories(tmp_path, ("UV",), None).changes
    with pytest.raises(ValueError):
        preview_categories(tmp_path, (), None)
