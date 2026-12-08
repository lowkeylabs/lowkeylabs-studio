"""Exercise batch relocation through the actual CLI."""

from pathlib import Path

import pytest
from click.testing import CliRunner

from lowkey_studies.cli import cli
from lowkey_studies.listing_cache import load_listing


@pytest.fixture
def repository(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> Path:
    for name in ("examples/a", "notes/b", "notes/c"):
        folder = tmp_path / "notebook" / name
        folder.mkdir(parents=True)
        (folder / "index.qmd").write_text("---\ntitle: Test\ncategories: [UV]\n---\n")
        (folder / "asset.bin").write_bytes(b"asset")
    monkeypatch.chdir(tmp_path)
    return tmp_path


@pytest.mark.parametrize("selection", [["1-2"], ["--filter", "categories=UV"]])
def test_batch(repository: Path, selection: list[str]) -> None:
    runner = CliRunner()
    assert runner.invoke(cli).exit_code == 0
    cache = load_listing(repository)
    command = [*selection, "--move", "products/ornaments"]
    result = runner.invoke(cli, command)
    assert result.exit_code == 0, result.output
    assert "Create directory: products/ornaments" in result.output
    assert not (repository / "notebook/products").exists()
    assert load_listing(repository) == cache
    result = runner.invoke(cli, [*command, "--apply"])
    assert result.exit_code == 0, result.output
    count = 2 if selection == ["1-2"] else 3
    assert f"Folders moved: {count}" in result.output
    asset = repository / "notebook/products/ornaments/a/asset.bin"
    assert asset.read_bytes() == b"asset"
    assert load_listing(repository) is None


def test_empty(repository: Path) -> None:
    runner = CliRunner()
    assert runner.invoke(cli).exit_code == 0
    cache = load_listing(repository)
    result = runner.invoke(
        cli, ["--filter", "title=missing", "--move", "new", "--apply"]
    )
    assert result.exit_code == 0, result.output
    assert "Folders moved: 0" in result.output
    assert not (repository / "notebook/new").exists()
    assert load_listing(repository) == cache


def test_partial(repository: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    runner = CliRunner()
    assert runner.invoke(cli).exit_code == 0
    original = Path.rename

    def fail(self: Path, target: Path) -> Path:
        if self.name == "b":
            raise OSError("simulated failure")
        return original(self, target)

    monkeypatch.setattr(Path, "rename", fail)
    result = runner.invoke(cli, ["1-3", "--move", "products", "--apply"])
    assert result.exit_code == 1, result.output
    assert "Folders moved: 1" in result.output
    assert "Pending: notes/b" in result.output
    assert "Pending: notes/c" in result.output
    assert "simulated failure" in result.output
    assert (repository / "notebook/products/a/index.qmd").is_file()
    assert (repository / "notebook/notes/b/index.qmd").is_file()
    assert load_listing(repository) is None
