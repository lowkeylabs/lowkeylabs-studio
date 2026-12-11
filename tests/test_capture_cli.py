"""Minimal creation and category inventory through the actual CLI."""

from pathlib import Path

import pytest
from click.testing import CliRunner

from lowkey_studies.cli import cli
from lowkey_studies.frontmatter import read_frontmatter


@pytest.fixture
def repository(tmp_path: Path) -> Path:
    notes = tmp_path / "notebook" / "notes"
    notes.mkdir(parents=True)
    (notes / "_index.qmd").write_text("---\n{}\n---\n\nBody\n")
    return tmp_path


@pytest.mark.parametrize("named", [True, False])
def test_create(repository: Path, named: bool) -> None:
    args = ["--repository-root", str(repository), "--new"]
    if named:
        args.append("Copper Pendant")
    answers = "n\ncreate\n" if named else "Revised title\nn\ncreate\n"
    result = CliRunner().invoke(cli, args, input=answers)
    assert result.exit_code == 0, result.output
    documents = list((repository / "notebook" / "notes").glob("*/index.qmd"))
    assert len(documents) == 1
    assert read_frontmatter(documents[0])["title"] == (
        "Copper Pendant" if named else "Revised title"
    )
    assert read_frontmatter(documents[0])["author"] == "lowkeylabs"
    if named:
        assert documents[0].parent.name == "copper-pendant"
    else:
        assert documents[0].parent.name.startswith("note-")


def test_default_title(repository: Path) -> None:
    result = CliRunner().invoke(
        cli,
        ["--repository-root", str(repository), "--new", "Copper"],
        input="n\ncreate\n",
    )
    assert result.exit_code == 0, result.output
    document = repository / "notebook/notes/copper/index.qmd"
    assert read_frontmatter(document)["title"] == "Copper"
    assert "Categories (" not in result.output


@pytest.mark.parametrize("extra", [["--categories"], ["--filter", "group=notes"]])
def test_conflicting_options(repository: Path, extra: list[str]) -> None:
    result = CliRunner().invoke(
        cli, ["--repository-root", str(repository), "--new", *extra]
    )
    assert result.exit_code == 2, result.output
    assert not list((repository / "notebook/notes").glob("*/index.qmd"))


def test_eof(repository: Path) -> None:
    result = CliRunner().invoke(cli, ["--repository-root", str(repository), "--new"])
    assert result.exit_code == 1
    assert "Aborted" in result.output
    assert not list((repository / "notebook/notes").glob("*/index.qmd"))


def test_categories(repository: Path) -> None:
    for group, category in [("examples", "Copper"), ("notes", "UV")]:
        entry = repository / "notebook" / group / "sample"
        entry.mkdir(parents=True)
        (entry / "index.qmd").write_text(f"---\ncategories: [{category}]\n---\n")
    args = ["--repository-root", str(repository), "--categories"]
    result = CliRunner().invoke(cli, args)
    assert result.exit_code == 0, result.output
    assert "Copper" in result.output and "UV" in result.output
    result = CliRunner().invoke(cli, [*args, "--filter", "group=examples"])
    assert result.exit_code == 0, result.output
    assert "Copper" in result.output and "UV" not in result.output


def test_empty_categories(repository: Path) -> None:
    result = CliRunner().invoke(
        cli, ["--repository-root", str(repository), "--categories"]
    )
    assert result.exit_code == 0, result.output
    assert "No categories" in result.output
