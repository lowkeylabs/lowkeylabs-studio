"""Click command contracts for explicit native project import."""

import json
from pathlib import Path
from zipfile import ZipFile

from click.testing import CliRunner

from lowkey_studies.cli import cli


def _xs(path: Path, identity: str) -> Path:
    path.parent.mkdir(parents=True, exist_ok=True)
    with ZipFile(path, "w") as archive:
        archive.writestr("project.json", json.dumps({"projectId": identity}))
    return path


def test_help_is_read_only() -> None:
    result = CliRunner().invoke(cli, ["--help"])
    assert result.exit_code == 0
    assert "import-projects" in result.output


def test_default_import_and_repeat(tmp_path: Path) -> None:
    (tmp_path / "notebook/notes").mkdir(parents=True)
    source = _xs(tmp_path / "local-projects/Sample.xs", "a")
    args = ["import-projects", "--repository-root", str(tmp_path)]
    runner = CliRunner()
    result = runner.invoke(cli, args)
    assert result.exit_code == 0, result.output
    assert "imported" in result.output.lower()
    destination = tmp_path / "notebook/notes/sample/Sample.xs"
    assert destination.read_bytes() == source.read_bytes()
    assert not (destination.parent / "index.qmd").exists()
    result = runner.invoke(cli, args)
    assert result.exit_code == 0
    assert "identical" in result.output.lower()


def test_missing_default_intake(tmp_path: Path) -> None:
    (tmp_path / "notebook/notes").mkdir(parents=True)
    result = CliRunner().invoke(
        cli, ["import-projects", "--repository-root", str(tmp_path)]
    )
    assert result.exit_code == 0
    assert "no" in result.output.lower()
    assert not (tmp_path / "local-projects").exists()


def test_explicit_source(tmp_path: Path) -> None:
    root = tmp_path / "repo"
    (root / "notebook/notes").mkdir(parents=True)
    source = _xs(tmp_path / "external files/Selected.xs", "a")
    _xs(root / "local-projects/Other.xs", "b")
    result = CliRunner().invoke(
        cli,
        ["import-projects", "--repository-root", str(root), "--source", str(source)],
    )
    assert result.exit_code == 0, result.output
    assert (
        root / "notebook/notes/selected/Selected.xs"
    ).read_bytes() == source.read_bytes()
    assert not (root / "notebook/notes/other").exists()


def test_missing_explicit_source(tmp_path: Path) -> None:
    (tmp_path / "notebook/notes").mkdir(parents=True)
    result = CliRunner().invoke(
        cli,
        [
            "import-projects",
            "--repository-root",
            str(tmp_path),
            "--source",
            "missing.xs",
        ],
    )
    assert result.exit_code != 0
    assert "missing.xs" in result.output
    assert "Error:" in result.output


def test_conflict_reported(tmp_path: Path) -> None:
    (tmp_path / "notebook/notes/sample").mkdir(parents=True)
    _xs(tmp_path / "local-projects/Sample.xs", "a")
    result = CliRunner().invoke(
        cli, ["import-projects", "--repository-root", str(tmp_path)]
    )
    assert result.exit_code == 1
    assert "collision" in result.output.lower()
    assert "Sample.xs" in result.output
    assert not tuple((tmp_path / "notebook/notes/sample").iterdir())


def test_malformed_source_reported(tmp_path: Path) -> None:
    (tmp_path / "notebook/notes").mkdir(parents=True)
    source = tmp_path / "bad.xs"
    source.write_bytes(b"invalid")
    result = CliRunner().invoke(
        cli,
        [
            "import-projects",
            "--repository-root",
            str(tmp_path),
            "--source",
            str(source),
        ],
    )
    assert result.exit_code == 1
    assert "Error:" in result.output
    assert "bad.xs" in result.output
    assert not tuple((tmp_path / "notebook/notes").iterdir())
