"""CLI normalization selection and mutation tests."""

from pathlib import Path

from click.testing import CliRunner

from lowkey_studies.cli import cli
from lowkey_studies.listing_cache import load_listing


def test_normalize_selection(tmp_path: Path) -> None:
    folder = tmp_path / "notebook/notes/a"
    folder.mkdir(parents=True)
    document = folder / "index.qmd"
    before = b"---\ntitle: A\ncategories: Creation\n---\nBody\n"
    document.write_bytes(before)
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
        result = runner.invoke(cli, [*base, *selection, "--normalize"])
        assert result.exit_code == 0, result.output
        assert "Documents affected: 1" in result.output
        assert "Documents modified: 0" in result.output
        assert document.read_bytes() == before
        assert load_listing(tmp_path) == cached
    result = runner.invoke(cli, [*base, "--normalize", "--apply"])
    assert result.exit_code == 0, result.output
    assert "Documents modified: 1" in result.output
    assert document.read_bytes() != before
    assert load_listing(tmp_path) == cached
    result = runner.invoke(cli, [*base, "--normalize"])
    assert "Documents affected: 0" in result.output


def test_normalize_conflicts(tmp_path: Path) -> None:
    runner = CliRunner()
    base = ["--repository-root", str(tmp_path), "--normalize"]
    for options in (["--audit"], ["--new"], ["--remove"], ["--categories"]):
        assert runner.invoke(cli, [*base, *options]).exit_code == 2
