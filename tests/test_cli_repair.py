"""CLI repair preview, apply, selections and safety."""

from pathlib import Path

import pytest
from click.testing import CliRunner

from lowkey_studies.cli import cli
from lowkey_studies.config_loader import StudioConfig
from lowkey_studies.frontmatter import read_frontmatter
from lowkey_studies.listing_cache import load_listing


@pytest.fixture(autouse=True)
def skip_image_dialog(monkeypatch: pytest.MonkeyPatch) -> None:
    def choose_image(folder: Path, config: StudioConfig) -> None:
        return None

    monkeypatch.setattr("lowkey_studies.cli_repair.choose_image", choose_image)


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
            cli,
            [*base, *selection, "--repair", "--interactive"],
            input="2026-11-28\n\ncancel\n",
        )
        assert result.exit_code == 0, result.output
        assert "Documents affected: 1" in result.output
        assert "Documents modified: 0" in result.output
        assert document.read_bytes() == before
    result = runner.invoke(
        cli,
        [*base, "--entry", "notes/a", "--repair", "--interactive"],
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


def test_explicit_repair(tmp_path: Path) -> None:
    document = _repo(tmp_path)
    before = document.read_bytes()
    runner = CliRunner()
    base = ["--repository-root", str(tmp_path), "--entry", "notes/a"]
    result = runner.invoke(cli, base)
    assert result.exit_code == 0, result.output
    assert load_listing(tmp_path) == (Path("notes/a"),)
    result = runner.invoke(cli, [*base, "--repair"])
    assert result.exit_code == 0, result.output
    assert "--interactive" in result.output
    args = [*base, "--repair", "status=active", "draft=false"]
    result = runner.invoke(cli, args)
    assert result.exit_code == 0, result.output
    assert document.read_bytes() == before
    result = runner.invoke(cli, [*args, "--apply"])
    assert result.exit_code == 0, result.output
    assert read_frontmatter(document)["status"] == "active"
    assert read_frontmatter(document)["draft"] is False


def test_interactive_default_apply_even_with_apply(tmp_path: Path) -> None:
    document = _repo(tmp_path)
    before = document.read_bytes()
    result = CliRunner().invoke(
        cli,
        ["--repository-root", str(tmp_path), "--repair", "--interactive", "--apply"],
        input="2026-11-28\n\n\n",
    )
    assert result.exit_code == 0, result.output
    assert "Documents modified: 1" in result.output
    assert read_frontmatter(document)["date"] == "2026-11-28"
    assert document.read_bytes() != before


def test_interactive_no_changes_needs_no_confirmation(tmp_path: Path) -> None:
    document = _repo(tmp_path)
    before = document.read_bytes()
    result = CliRunner().invoke(
        cli,
        ["--repository-root", str(tmp_path), "--repair", "--interactive"],
        input="\n\n",
    )
    assert result.exit_code == 0, result.output
    assert "Apply or cancel" not in result.output
    assert "Documents modified: 0" in result.output
    assert document.read_bytes() == before
