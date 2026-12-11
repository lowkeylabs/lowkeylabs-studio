"""Incremental category maintenance through the public CLI."""

from pathlib import Path

import pytest
from click.testing import CliRunner

from lowkey_studies.cli import cli
from lowkey_studies.frontmatter import read_frontmatter


def _entry(root: Path, name: str, categories: str = "") -> Path:
    folder = root / "notebook" / "notes" / name
    folder.mkdir(parents=True)
    document = folder / "index.qmd"
    document.write_text(
        f"---\ntitle: {name}\ndate: 2026-10-28\n{categories}---\nBody\n",
        encoding="utf-8",
    )
    return document


def test_batch_append(tmp_path: Path) -> None:
    a = _entry(tmp_path, "a", "categories: [Creation, Diode]\n")
    b = _entry(tmp_path, "b", "categories: [Creation, ornament]\n")
    c = _entry(tmp_path, "c")
    before = {path: path.read_bytes() for path in (a, b, c)}
    args = [
        "--repository-root",
        str(tmp_path),
        "--filter",
        "date=2026-10-28",
        "--repair",
        "categories+=Ornament",
    ]
    runner = CliRunner()
    result = runner.invoke(cli, args)
    assert result.exit_code == 0, result.output
    assert "Documents affected: 2" in result.output
    assert all(path.read_bytes() == data for path, data in before.items())
    result = runner.invoke(cli, [*args, "--apply"])
    assert result.exit_code == 0, result.output
    assert "Documents modified: 2" in result.output
    assert read_frontmatter(a)["categories"] == ["Creation", "Diode", "Ornament"]
    assert read_frontmatter(c)["categories"] == ["Ornament"]
    assert b.read_bytes() == before[b]
    after = {path: path.read_bytes() for path in (a, b, c)}
    result = runner.invoke(cli, [*args, "--apply"])
    assert result.exit_code == 0, result.output
    assert "Documents modified: 0" in result.output
    assert all(path.read_bytes() == data for path, data in after.items())


@pytest.mark.parametrize(
    ("initial", "assignment", "expected"),
    [
        (
            "[Study]",
            "categories+=[Laser, laser, Ornament]",
            ["Study", "Laser", "Ornament"],
        ),
        ("[Study, Ornament]", "categories-=ornament", ["Study"]),
        ("[Ornament]", "categories-=Ornament", []),
        ("Study", "categories+=Laser", ["Study", "Laser"]),
        ("[Study]", "categories=[Laser]", ["Laser"]),
    ],
)
def test_category_operations(
    tmp_path: Path, initial: str, assignment: str, expected: list[str]
) -> None:
    document = _entry(tmp_path, "a", f"categories: {initial}\n")
    result = CliRunner().invoke(
        cli,
        [
            "--repository-root",
            str(tmp_path),
            "--entry",
            "notes/a",
            "--repair",
            assignment,
            "--apply",
        ],
    )
    assert result.exit_code == 0, result.output
    assert read_frontmatter(document)["categories"] == expected
    assert document.read_bytes().endswith(b"---\nBody\n")


@pytest.mark.parametrize(
    "assignment", ["categories+=[]", "categories-=[1]", "title+=x"]
)
def test_invalid_operation(tmp_path: Path, assignment: str) -> None:
    document = _entry(tmp_path, "a", "categories: [Study]\n")
    before = document.read_bytes()
    result = CliRunner().invoke(
        cli,
        [
            "--repository-root",
            str(tmp_path),
            "--entry",
            "notes/a",
            "--repair",
            assignment,
            "--apply",
        ],
    )
    assert result.exit_code != 0
    assert document.read_bytes() == before
