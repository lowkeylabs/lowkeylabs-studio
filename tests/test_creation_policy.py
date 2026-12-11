"""Policy-aware creation contracts independent of the authored Notebook."""

from datetime import datetime
from pathlib import Path

import click
import pytest

from lowkey_studies.creation_policy import create_interactive
from lowkey_studies.frontmatter import read_frontmatter


def _template(root: Path) -> Path:
    notebook = root / "notebook"
    notes = notebook / "notes"
    notes.mkdir(parents=True)
    (notes / "_index.qmd").write_text(
        "---\ntitle: prompt\ncategories: [prompt]\ndescription: prompt\n"
        "author: lowkeylabs\ncustom: retained\n---\nBody\n"
    )
    return notebook


def test_policy_creation(tmp_path: Path) -> None:
    notebook = _template(tmp_path)
    answers = iter(["", "Study", "Description", "", "Overview", "n", ""])
    document = create_interactive(
        notebook,
        "Example",
        now=datetime(2026, 12, 11),
        ask=lambda _: next(answers),
    )
    metadata = read_frontmatter(document)
    assert metadata["date"] == "2026-12-11"
    assert metadata["categories"] == ["Study"]
    assert metadata["abstract"] == "Overview"
    assert metadata["custom"] == "retained"
    assert document.read_bytes().endswith(b"Body\n")


def test_policy_creation_cancel(tmp_path: Path) -> None:
    notebook = _template(tmp_path)
    answers = iter(["", "Study", "Description", "", "", "n", "cancel"])
    with pytest.raises(click.Abort):
        create_interactive(notebook, "Example", ask=lambda _: next(answers))
    assert not (notebook / "notes" / "example").exists()
