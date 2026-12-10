"""Audit selection and read-only acceptance."""

from pathlib import Path

from click.testing import CliRunner

from lowkey_studies.cli import cli
from lowkey_studies.listing_cache import load_listing


def test_audit_selection(tmp_path: Path) -> None:
    folder = tmp_path / "notebook/notes/a"
    folder.mkdir(parents=True)
    document = folder / "index.qmd"
    document.write_text("---\ntitle: A\ncategories: [Creation]\n---\nBody\n")
    before = document.read_bytes()
    runner = CliRunner()
    base = ["--repository-root", str(tmp_path)]
    assert runner.invoke(cli, base).exit_code == 0
    cached = load_listing(tmp_path)
    for selection in (
        [],
        ["1"],
        ["--entry", "notes/a"],
        ["--filter", "categories=Creation"],
    ):
        result = runner.invoke(cli, [*base, *selection, "--audit"])
        assert result.exit_code == 0, result.output
        assert "Entries audited: 1" in result.output
        assert "resource: before:" in result.output
        assert document.read_bytes() == before
        assert load_listing(tmp_path) == cached
    assert runner.invoke(cli, [*base, "--audit", "--apply"]).exit_code == 2
