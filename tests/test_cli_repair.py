"""CLI repair preview, apply, selections and safety."""

from pathlib import Path

from click.testing import CliRunner

from lowkey_studies.cli import cli
from lowkey_studies.frontmatter import read_frontmatter
from lowkey_studies.listing_cache import load_listing


def _repo(tmp_path: Path) -> Path:
    folder = tmp_path / "notebook/notes/a"
    folder.mkdir(parents=True)
    (folder / "index.qmd").write_bytes(
        b"---\ntitle: Example\n"
        b"description: Example description\n"
        b"author: lowkeylabs\n"
        b"categories: [Study]\n---\nBody\n"
    )
    return folder / "index.qmd"


def test_repair_preview_and_apply(tmp_path: Path) -> None:
    document = _repo(tmp_path)
    before = document.read_bytes()
    runner = CliRunner()
    base = ["--repository-root", str(tmp_path)]
    assert runner.invoke(cli, base).exit_code == 0
    cache = load_listing(tmp_path)
    for selection in (["1"], ["--entry", "notes/a"], ["--filter", "categories=Study"]):
        result = runner.invoke(
            cli, [*base, *selection, "--repair"], input="2026-11-28\n\n\n"
        )
        assert result.exit_code == 0, result.output
        assert "Documents affected: 1" in result.output
        assert "Documents modified: 0" in result.output
        assert document.read_bytes() == before
    result = runner.invoke(
        cli,
        [*base, "--entry", "notes/a", "--repair", "--apply"],
        input="2026-11-28\n\n\n",
    )
    assert result.exit_code == 0, result.output
    assert "Documents modified: 1" in result.output
    assert read_frontmatter(document)["date"] == "2026-11-28"
    assert document.read_bytes().endswith(b"---\nBody\n")
    assert load_listing(tmp_path) == cache


def test_repair_conflicts(tmp_path: Path) -> None:
    runner = CliRunner()
    base = ["--repository-root", str(tmp_path), "--repair"]
    for extra in (["--normalize"], ["--audit"], ["--new"], ["--move", "x"]):
        assert runner.invoke(cli, [*base, *extra]).exit_code == 2
