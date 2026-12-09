from pathlib import Path

import pytest
from click.testing import CliRunner

from lowkey_studies.cli import cli

URL = "https://www.youtube.com/watch?v=oAnziJrQTBA"


@pytest.fixture
def repository(tmp_path: Path) -> Path:
    entry = tmp_path / "notebook" / "notes" / "example"
    entry.mkdir(parents=True)

    (entry / "index.qmd").write_text(
        "---\ntitle: Example\n---\nOriginal body.\n",
        encoding="utf-8",
    )

    (tmp_path / "studio.toml").write_text(
        """
[resource.required.provider]
youtube = ["url", "title", "note"]
""",
        encoding="utf-8",
    )

    return tmp_path


def test_numeric_url_acquisition(repository: Path) -> None:
    runner = CliRunner()
    prefix = ["--repository-root", str(repository)]

    listing = runner.invoke(cli, prefix)
    assert listing.exit_code == 0, listing.output

    result = runner.invoke(
        cli,
        [
            *prefix,
            "1",
            "--url",
            URL,
            "--property",
            "title=Plate preparation",
            "--property",
            "note=Reference material",
        ],
    )

    assert result.exit_code == 0, result.output
    assert "Document changed: True" in result.output

    document = repository / "notebook" / "notes" / "example" / "index.qmd"

    assert URL in document.read_text(encoding="utf-8")


def test_prompt_for_required_properties(
    repository: Path,
) -> None:
    runner = CliRunner()
    prefix = ["--repository-root", str(repository)]

    assert runner.invoke(cli, prefix).exit_code == 0

    result = runner.invoke(
        cli,
        [*prefix, "1", "--url", URL],
        input="Plate preparation\nReference material\n",
    )

    assert result.exit_code == 0, result.output
    assert "title:" in result.output
    assert "note:" in result.output


@pytest.mark.parametrize(
    "arguments",
    [
        ["--url", URL],
        ["1", "--property", "title=Example"],
        ["1", "--url", URL, "--source", "downloads"],
        ["1", "--url", URL, "--select", "image"],
        ["1", "--url", URL, "--overwrite"],
        ["1", "--url", URL, "--apply"],
    ],
)
def test_invalid_combinations(
    repository: Path,
    arguments: list[str],
) -> None:
    runner = CliRunner()
    prefix = ["--repository-root", str(repository)]

    assert runner.invoke(cli, prefix).exit_code == 0

    result = runner.invoke(
        cli,
        [*prefix, *arguments],
    )

    assert result.exit_code == 2, result.output
