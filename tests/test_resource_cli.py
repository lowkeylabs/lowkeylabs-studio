"""Exercise resource acquisition through the real root CLI."""

from pathlib import Path

import pytest
from click.testing import CliRunner

from lowkey_studies import cli as cli_module
from lowkey_studies.frontmatter import read_frontmatter
from lowkey_studies.listing_cache import load_listing


@pytest.fixture
def repository(tmp_path: Path) -> Path:
    for name in ("a", "b"):
        entry = tmp_path / "notebook" / "notes" / name
        entry.mkdir(parents=True)
        (entry / "index.qmd").write_text("---\ntitle: Note\n---\nBody\n")
    source = tmp_path / "camera"
    source.mkdir()
    (source / "photo.jpg").write_bytes(b"photo")
    (tmp_path / "studio.toml").write_text('[sources.camera]\npath = "camera"\n')
    return tmp_path


def test_acquire(repository: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    def select(directory: Path, *, multiple: bool) -> tuple[Path, ...]:
        assert directory == repository / "camera"
        assert multiple
        return (directory / "photo.jpg",)

    monkeypatch.setattr(cli_module, "select_files", select)
    runner = CliRunner()
    args = ["--repository-root", str(repository)]
    assert runner.invoke(cli_module.cli, args).exit_code == 0
    command = [*args, "1", "--source=camera"]
    result = runner.invoke(cli_module.cli, command)
    assert result.exit_code == 0, result.output
    entry = repository / "notebook/notes/a"
    assert (entry / "photo.jpg").read_bytes() == b"photo"
    assert "studio-resources" in read_frontmatter(entry / "index.qmd")
    before = (entry / "index.qmd").read_bytes()
    assert runner.invoke(cli_module.cli, command).exit_code == 0
    assert (entry / "index.qmd").read_bytes() == before
    assert load_listing(repository) == (Path("notes/a"), Path("notes/b"))


def test_cancel(repository: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    def select(directory: Path, *, multiple: bool) -> tuple[Path, ...]:
        assert directory == repository / "camera"
        assert not multiple
        return ()

    monkeypatch.setattr(cli_module, "select_files", select)
    runner = CliRunner()
    args = ["--repository-root", str(repository)]
    assert runner.invoke(cli_module.cli, args).exit_code == 0
    result = runner.invoke(
        cli_module.cli, [*args, "1", "--source=camera", "--select=image"]
    )
    assert result.exit_code == 0, result.output
    assert "cancel" in result.output.lower()
    assert not (repository / "notebook/notes/a/photo.jpg").exists()


@pytest.mark.parametrize(
    "options",
    [
        ["--source=camera"],
        ["1-2", "--source=camera"],
        ["1", "--select=image"],
        ["1", "--source=camera", "--apply"],
        ["1", "--source=camera", "--overwrite"],
        ["1", "--source=camera", "--move=notes"],
        ["1", "--new", "another", "--source=camera"],
    ],
)
def test_invalid(
    repository: Path, options: list[str], monkeypatch: pytest.MonkeyPatch
) -> None:
    def unexpected_dialog(directory: Path, *, multiple: bool) -> tuple[Path, ...]:
        pytest.fail(f"Invalid command opened dialog: {directory}, {multiple}")

    monkeypatch.setattr(cli_module, "select_files", unexpected_dialog)
    runner = CliRunner()
    args = ["--repository-root", str(repository)]
    assert runner.invoke(cli_module.cli, args).exit_code == 0
    result = runner.invoke(cli_module.cli, [*args, *options])
    assert result.exit_code == 2, result.output
