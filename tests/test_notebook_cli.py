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


def test_filtered_listing(tmp_path: Path) -> None:
    for name, title in (("a", "Airbrush"), ("b", "Copper")):
        entry = tmp_path / "notebook" / name
        entry.mkdir(parents=True)
        (entry / "index.qmd").write_text(
            f"---\ntitle: {title}\ncategories: [UV]\n---\n", encoding="utf-8"
        )
    result = CliRunner().invoke(
        cli,
        [
            "--repository-root",
            str(tmp_path),
            "--filter",
            "categories=uv",
            "--filter",
            "title contains (brush)",
        ],
    )
    assert result.exit_code == 0, result.output
    assert "Airbrush" in result.output
    assert "Copper" not in result.output


def test_invalid_filter(tmp_path: Path) -> None:
    (tmp_path / "notebook").mkdir()
    result = CliRunner().invoke(
        cli, ["--repository-root", str(tmp_path), "--filter", "tools=UV, MOPA"]
    )
    assert result.exit_code == 1
    assert "column" in result.output


def test_filter_with_maintenance_command() -> None:
    result = CliRunner().invoke(cli, ["--filter", "group=notes", "init-studies"])
    assert result.exit_code == 2
    assert "only supported for Notebook listing" in result.output
