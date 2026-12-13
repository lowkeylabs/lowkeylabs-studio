"""Verify editor launch arguments without starting an external editor."""

from pathlib import Path
from unittest.mock import patch

import pytest
from click.testing import CliRunner

from lowkey_studies.cli import cli
from lowkey_studies.listing_cache import save_listing


@pytest.mark.parametrize(
    ("selector", "names"),
    [
        (["1-2"], ["a", "b"]),
        (["--entry", "notes/a"], ["a"]),
        (["--filter", "categories=Study"], ["a", "b"]),
        (["--filter", "title=missing"], []),
    ],
)
def test_open(tmp_path: Path, selector: list[str], names: list[str]) -> None:
    for name in ("a", "b"):
        folder = tmp_path / "notebook/notes" / name
        folder.mkdir(parents=True)
        (folder / "index.qmd").write_text(
            f"---\ntitle: {name}\ncategories: [Study]\n---\nBody\n"
        )
    save_listing(tmp_path, (Path("notes/a"), Path("notes/b")))
    before = {p: p.read_bytes() for p in tmp_path.rglob("*.qmd")}
    with patch("lowkey_studies.cli_open.subprocess.run") as launch:
        result = CliRunner().invoke(
            cli, ["--repository-root", str(tmp_path), *selector, "--open"]
        )
        assert result.exit_code == 0, result.output
        if names:
            launch.assert_called_once_with(
                [
                    "code",
                    "--reuse-window",
                    *[
                        str(tmp_path / "notebook/notes" / name / "index.qmd")
                        for name in names
                    ],
                ],
                check=True,
            )
        else:
            launch.assert_not_called()
    assert all(p.read_bytes() == data for p, data in before.items())


@pytest.mark.parametrize("options", [[], ["--audit"], ["--apply"], ["--repair"]])
def test_open_rejects_unsafe_combinations(options: list[str]) -> None:
    result = CliRunner().invoke(cli, ["--open", *options])
    assert result.exit_code == 2, result.output
