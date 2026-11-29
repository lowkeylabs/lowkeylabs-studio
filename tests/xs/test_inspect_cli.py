from pathlib import Path

from click.testing import CliRunner

from lowkey_studies.cli import cli


def test_inspect_cli(xs_path: Path) -> None:
    before = xs_path.read_bytes()
    result = CliRunner().invoke(
        cli, ["inspect-project", str(xs_path), "--format", "json"]
    )
    assert result.exit_code == 0, result.output
    assert '"technology": "uv"' in result.output
    assert xs_path.read_bytes() == before


def test_invalid_project(tmp_path: Path) -> None:
    path = tmp_path / "invalid.xs"
    path.write_bytes(b"invalid")
    result = CliRunner().invoke(cli, ["inspect-project", str(path)])
    assert result.exit_code != 0
    assert "Invalid XS project" in result.output


def test_missing_project(tmp_path: Path) -> None:
    result = CliRunner().invoke(cli, ["inspect-project", str(tmp_path / "missing.xs")])
    assert result.exit_code != 0
