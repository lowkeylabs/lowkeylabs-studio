"""CLI contracts for explicit study initialization."""

from pathlib import Path

import pytest
from click.testing import CliRunner

from lowkey_studies.cli import cli


def test_init_help() -> None:
    runner = CliRunner()
    assert "init-studies" in runner.invoke(cli, ["--help"]).output
    result = runner.invoke(cli, ["init-studies", "--help"])
    assert result.exit_code == 0
    assert "--repository-root" in result.output


def test_init_and_repeat(tmp_path: Path) -> None:
    study = tmp_path / "notebook/notes/manual"
    study.mkdir(parents=True)
    existing = tmp_path / "notebook/notes/existing/index.qmd"
    existing.parent.mkdir()
    existing.write_bytes(b"Original\r\n")
    intake = tmp_path / "local-projects/private.xs"
    intake.parent.mkdir()
    intake.write_bytes(b"not an archive")
    runner = CliRunner()
    args = ["init-studies", "--repository-root", str(tmp_path)]
    result = runner.invoke(cli, args)
    assert result.exit_code == 0, result.output
    assert "created:" in result.output
    document = study / "index.qmd"
    assert str(document) in result.output
    original = document.read_bytes()
    result = runner.invoke(cli, args)
    assert result.exit_code == 0, result.output
    assert "No study documents" in result.output
    assert document.read_bytes() == original
    assert existing.read_bytes() == b"Original\r\n"
    assert intake.read_bytes() == b"not an archive"
    assert not (tmp_path / "notebook/notes/private").exists()


def test_init_default_root(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.chdir(tmp_path)
    study = tmp_path / "notebook/notes" / "sample"
    study.mkdir(parents=True)

    result = CliRunner().invoke(cli, ["init-studies"])

    assert result.exit_code == 0, result.output
    assert (study / "index.qmd").is_file()


def test_init_missing_collection(tmp_path: Path) -> None:
    result = CliRunner().invoke(
        cli, ["init-studies", "--repository-root", str(tmp_path)]
    )
    assert result.exit_code == 1
    assert "Error:" in result.output
    assert "notebook" in result.output
    assert not (tmp_path / "notebook").exists()


def test_init_invalid_document(tmp_path: Path) -> None:
    missing = tmp_path / "notebook/notes/a"
    missing.mkdir(parents=True)
    invalid = tmp_path / "notebook/notes/z/index.qmd"
    invalid.mkdir(parents=True)
    result = CliRunner().invoke(
        cli, ["init-studies", "--repository-root", str(tmp_path)]
    )
    assert result.exit_code == 1
    assert "Error:" in result.output
    assert "index.qmd" in result.output
    assert not (missing / "index.qmd").exists()
