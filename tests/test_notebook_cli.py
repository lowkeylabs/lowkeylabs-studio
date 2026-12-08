"""Bare LKS listing contract."""

from pathlib import Path

from click.testing import CliRunner

from lowkey_studies.cli import cli


def test_bare_listing(tmp_path: Path) -> None:
    root = tmp_path / "notebook"
    for name in ("z", "a/deep"):
        entry = root / name
        entry.mkdir(parents=True)
        (entry / "index.qmd").write_text("---\ntitle: Example\n---\n")
    result = CliRunner().invoke(cli, ["--repository-root", str(tmp_path)])
    assert result.exit_code == 0, result.output
    assert "PATH" in result.output
    assert "TITLE" in result.output
    assert result.output.index("a/deep") < result.output.index("z ")
    assert "Example" in result.output


def test_empty_listing(tmp_path: Path) -> None:
    (tmp_path / "notebook").mkdir()
    result = CliRunner().invoke(cli, ["--repository-root", str(tmp_path)])
    assert result.exit_code == 0
    assert "No Notebook entries" in result.output


def test_missing_notebook(tmp_path: Path) -> None:
    result = CliRunner().invoke(cli, ["--repository-root", str(tmp_path)])
    assert result.exit_code == 1
    assert "Error:" in result.output
