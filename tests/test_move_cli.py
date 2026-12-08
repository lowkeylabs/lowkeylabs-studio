"""CLI relocation preview and explicit application."""

from pathlib import Path

import pytest
from click.testing import CliRunner

from lowkey_studies.cli import cli


@pytest.fixture
def repository(tmp_path: Path) -> Path:
    source = tmp_path / "notebook/notes/example"
    source.mkdir(parents=True)
    (source / "index.qmd").write_bytes(b"---\ntitle: Example\n---\nBody\n")
    (source / "asset.bin").write_bytes(b"asset")
    (tmp_path / "notebook/studies").mkdir()
    return tmp_path


@pytest.mark.parametrize(
    ("action", "target", "destination"),
    [
        ("--move", "studies", "studies/example"),
        ("--rename", "renamed", "notes/renamed"),
    ],
)
def test_preview_apply(
    repository: Path, action: str, target: str, destination: str
) -> None:
    source = repository / "notebook/notes/example"
    dest = repository / "notebook" / destination
    args = [
        "--repository-root",
        str(repository),
        "--entry",
        "notes/example",
        action,
        target,
    ]
    result = CliRunner().invoke(cli, args)
    assert result.exit_code == 0, result.output
    assert "Folders moved: 0" in result.output
    assert "/notebook/notes/example/index.html" in result.output
    assert source.exists() and not dest.exists()
    result = CliRunner().invoke(cli, [*args, "--apply"])
    assert result.exit_code == 0, result.output
    assert "Folders moved: 1" in result.output
    assert not source.exists()
    assert (dest / "asset.bin").read_bytes() == b"asset"
    assert (dest / "index.qmd").read_bytes() == b"---\ntitle: Example\n---\nBody\n"


@pytest.mark.parametrize(
    "args",
    [
        ["--entry", "notes/example"],
        ["--move", "studies"],
        ["--entry", "notes/example", "--move", "studies", "--rename", "x"],
        ["--entry", "notes/example", "--move", "studies", "--categories"],
        ["--entry", "notes/example", "--move", "studies", "--filter", "title=x"],
        ["--entry", "notes/example", "--move", "studies", "--new"],
        ["--entry", "notes/example", "--move", "studies", "--remove"],
        ["--entry", "notes/example", "--move", "studies", "--merge", "x"],
        ["--entry", "notes/example", "--move", "studies", "init-studies"],
    ],
)
def test_invalid(repository: Path, args: list[str]) -> None:
    result = CliRunner().invoke(cli, ["--repository-root", str(repository), *args])
    assert result.exit_code == 2, result.output
    assert (repository / "notebook/notes/example/index.qmd").is_file()
    assert not (repository / "notebook/studies/example").exists()
