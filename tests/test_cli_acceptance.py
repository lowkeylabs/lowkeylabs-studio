"""Automated acceptance workflows using an isolated working directory."""

from pathlib import Path

import pytest
from click.testing import CliRunner

from lowkey_studies.cli import cli
from lowkey_studies.listing_cache import load_listing


@pytest.fixture
def workspace(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> Path:
    notes = tmp_path / "notebook/notes"
    notes.mkdir(parents=True)
    (notes / "_index.qmd").write_text("---\ntitle: prompt\n---\nBody\n")
    (tmp_path / "notebook/fabrications").mkdir()
    monkeypatch.chdir(tmp_path)
    return tmp_path


def test_capture_curate_workflow(workspace: Path) -> None:
    runner = CliRunner()
    result = runner.invoke(
        cli, ["--new", "Numeric Move Test"], input="\n\n\n\n\n\nn\ncreate\n"
    )
    assert result.exit_code == 0, result.output
    source = workspace / "notebook/notes/numeric-move-test"
    original = (source / "index.qmd").read_bytes()
    (source / "asset.bin").write_bytes(b"asset")
    query = ["--filter", 'title="Numeric Move Test"']
    result = runner.invoke(cli, query)
    assert result.exit_code == 0, result.output
    assert load_listing(workspace) == (Path("notes/numeric-move-test"),)
    command = ["1", "--move", "fabrications"]
    result = runner.invoke(cli, command)
    assert result.exit_code == 0, result.output
    assert "Folders moved: 0" in result.output
    assert (source / "index.qmd").read_bytes() == original
    result = runner.invoke(cli, [*command, "--apply"])
    assert result.exit_code == 0, result.output
    assert not source.exists()
    destination = workspace / "notebook/fabrications/numeric-move-test"
    assert (destination / "index.qmd").read_bytes() == original
    assert (destination / "asset.bin").read_bytes() == b"asset"
    assert load_listing(workspace) is None
    assert runner.invoke(cli, ["1"]).exit_code == 1
    result = runner.invoke(cli, query)
    assert result.exit_code == 0, result.output
    result = runner.invoke(cli, ["1"])
    assert result.exit_code == 0, result.output
    assert "1  fabrications/numeric-move-test" in result.output


def _entry(root: Path, name: str) -> Path:
    folder = root / "notebook/notes" / name
    folder.mkdir()
    (folder / "index.qmd").write_text(f"---\ntitle: {name}\n---\n")
    return folder


def test_listing_survives_insert_and_category_inventory(workspace: Path) -> None:
    _entry(workspace, "b")
    _entry(workspace, "c")
    runner = CliRunner()
    assert runner.invoke(cli).exit_code == 0
    _entry(workspace, "a")
    assert runner.invoke(cli, ["--categories"]).exit_code == 0
    result = runner.invoke(cli, ["2"])
    assert result.exit_code == 0, result.output
    assert "2  notes/c" in result.output
    assert load_listing(workspace) == (Path("notes/b"), Path("notes/c"))


def test_failed_rename_invalidates_cache(
    workspace: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    source = _entry(workspace, "a")
    runner = CliRunner()
    assert runner.invoke(cli).exit_code == 0

    def fail_rename(self: Path, target: str | Path) -> Path:
        raise OSError("simulated rename failure")

    monkeypatch.setattr(Path, "rename", fail_rename)
    result = runner.invoke(cli, ["1", "--rename", "b", "--apply"])
    assert result.exit_code == 1, result.output
    assert "simulated rename failure" in result.output
    assert (source / "index.qmd").is_file()
    assert not (source.parent / "b").exists()
    assert load_listing(workspace) is None


@pytest.mark.parametrize(
    "command", ["init-studies", "import-projects", "inspect-project"]
)
def test_legacy_help(workspace: Path, command: str) -> None:
    result = CliRunner().invoke(cli, [command, "--help"])
    assert result.exit_code == 0, result.output
    assert "Usage:" in result.output
    assert load_listing(workspace) is None
