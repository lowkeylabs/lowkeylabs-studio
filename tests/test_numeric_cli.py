"""Numeric CLI selection preserves the last displayed mapping."""

from pathlib import Path

import pytest
from click.testing import CliRunner

from lowkey_studies.cli import cli
from lowkey_studies.listing_cache import load_listing


@pytest.fixture
def repository(tmp_path: Path) -> Path:
    for name, category in (("a", "Copper"), ("b", "UV"), ("c", "UV")):
        folder = tmp_path / "notebook/notes" / name
        folder.mkdir(parents=True)
        (folder / "index.qmd").write_text(
            f"---\ntitle: {name}\ncategories: [{category}]\n---\nBody\n"
        )
    (tmp_path / "notebook/studies").mkdir()
    return tmp_path


def test_filtered_selection(repository: Path) -> None:
    runner = CliRunner()
    args = ["--repository-root", str(repository)]
    result = runner.invoke(cli, [*args, "--filter", "categories=UV"])
    assert result.exit_code == 0, result.output
    assert load_listing(repository) == (Path("notes/b"), Path("notes/c"))
    result = runner.invoke(cli, ["2", *args])
    assert result.exit_code == 0, result.output
    assert "2  notes/c" in result.output
    assert load_listing(repository) == (Path("notes/b"), Path("notes/c"))
    result = runner.invoke(cli, [*args, "1-2"])
    assert result.exit_code == 0, result.output
    assert "notes/b" in result.output and "notes/c" in result.output


def test_empty_listing(repository: Path) -> None:
    runner = CliRunner()
    args = ["--repository-root", str(repository)]
    assert runner.invoke(cli, args).exit_code == 0
    assert runner.invoke(cli, [*args, "--filter", "title=missing"]).exit_code == 0
    assert load_listing(repository) == ()
    assert runner.invoke(cli, [*args, "1"]).exit_code != 0


@pytest.mark.parametrize(
    ("action", "target", "destination"),
    [("--move", "studies", "studies/a"), ("--rename", "new", "notes/new")],
)
def test_relocation(
    repository: Path, action: str, target: str, destination: str
) -> None:
    runner = CliRunner()
    args = ["--repository-root", str(repository)]
    assert runner.invoke(cli, args).exit_code == 0
    command = [*args, "1", action, target]
    result = runner.invoke(cli, command)
    assert result.exit_code == 0, result.output
    assert "Folders moved: 0" in result.output
    assert load_listing(repository) is not None
    result = runner.invoke(cli, [*command, "--apply"])
    assert result.exit_code == 0, result.output
    assert (repository / "notebook" / destination / "index.qmd").is_file()
    assert load_listing(repository) is None


@pytest.mark.parametrize(
    "options",
    [
        ["1-2", "--move", "studies", "--apply"],
        ["1", "--filter", "title=a"],
        ["1", "--entry", "notes/a"],
        ["1", "--categories"],
        ["1", "--apply"],
        ["1", "--new"],
    ],
)
def test_incompatible(repository: Path, options: list[str]) -> None:
    runner = CliRunner()
    args = ["--repository-root", str(repository)]
    assert runner.invoke(cli, args).exit_code == 0
    result = runner.invoke(cli, [*args, *options])
    assert result.exit_code == 2, result.output
    assert (repository / "notebook/notes/a/index.qmd").is_file()
    assert load_listing(repository) is not None


def test_legacy_help() -> None:
    result = CliRunner().invoke(cli, ["init-studies", "--help"])
    assert result.exit_code == 0, result.output
    assert "--repository-root" in result.output
