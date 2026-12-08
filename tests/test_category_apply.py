"""Category maintenance CLI and stale-plan protection."""

from pathlib import Path

import pytest
from click.testing import CliRunner

from lowkey_studies.category_apply import apply_categories
from lowkey_studies.category_preview import preview_categories
from lowkey_studies.cli import cli


@pytest.fixture
def document(tmp_path: Path) -> Path:
    path = tmp_path / "notebook/notes/example/index.qmd"
    path.parent.mkdir(parents=True)
    path.write_bytes(b"---\ntitle: Example\ncategories: [UV, Copper]\n---\nBody\n")
    return path


@pytest.mark.parametrize(
    "action", [["--rename", "Laser"], ["--merge", "Laser"], ["--remove"]]
)
def test_preview_apply(tmp_path: Path, document: Path, action: list[str]) -> None:
    before = document.read_bytes()
    args = ["--repository-root", str(tmp_path), "--categories", "UV", *action]
    result = CliRunner().invoke(cli, args)
    assert result.exit_code == 0, result.output
    assert "Documents modified: 0" in result.output
    assert document.read_bytes() == before
    result = CliRunner().invoke(cli, [*args, "--apply"])
    assert result.exit_code == 0, result.output
    assert "Documents modified: 1" in result.output
    assert b"UV" not in document.read_bytes()
    assert document.read_bytes().endswith(b"---\nBody\n")


def test_stale(tmp_path: Path, document: Path) -> None:
    plan = preview_categories(tmp_path, ("UV",), "Laser")
    document.write_bytes(document.read_bytes() + b"New text\n")
    before = document.read_bytes()
    with pytest.raises(ValueError, match="changed since preview"):
        apply_categories(tmp_path, plan)
    assert document.read_bytes() == before


@pytest.mark.parametrize(
    "args",
    [
        ["--apply"],
        ["--categories", "UV"],
        ["--categories", "UV", "--remove", "--rename", "Laser"],
        ["--categories", "UV", "--remove", "--filter", "title=Example"],
    ],
)
def test_invalid(tmp_path: Path, document: Path, args: list[str]) -> None:
    before = document.read_bytes()
    result = CliRunner().invoke(cli, ["--repository-root", str(tmp_path), *args])
    assert result.exit_code != 0
    assert document.read_bytes() == before
