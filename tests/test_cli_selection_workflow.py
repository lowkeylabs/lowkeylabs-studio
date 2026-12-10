"""Verify category inventory and numeric selection remain independent."""

from pathlib import Path

from click.testing import CliRunner

from lowkey_studies.cli import cli
from lowkey_studies.listing_cache import load_listing


def test_filtered_inventory_preserves_selection(tmp_path: Path) -> None:
    for name, category in (("a", "Creation"), ("b", "Study")):
        folder = tmp_path / "notebook/notes" / name
        folder.mkdir(parents=True)
        (folder / "index.qmd").write_text(
            f"---\ntitle: {name}\ncategories: [{category}]\n---\n",
            encoding="utf-8",
        )
    runner = CliRunner()
    base = ["--repository-root", str(tmp_path)]
    result = runner.invoke(cli, base)
    assert result.exit_code == 0, result.output
    cached = load_listing(tmp_path)
    result = runner.invoke(
        cli, [*base, "--filter", "categories=Creation", "--categories"]
    )
    assert result.exit_code == 0, result.output
    assert "Creation" in result.output
    assert "Study" not in result.output
    assert load_listing(tmp_path) == cached
    result = runner.invoke(cli, [*base, "2"])
    assert result.exit_code == 0, result.output
    assert "notes/b" in result.output
    assert load_listing(tmp_path) == cached
