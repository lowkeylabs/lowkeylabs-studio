"""Interactive capture contracts using temporary Notebook roots."""

from pathlib import Path

import pytest

from lowkey_studies.creation import create_note
from lowkey_studies.frontmatter import read_frontmatter
from lowkey_studies.prompting import prompt_note


def test_prompt_note(tmp_path: Path) -> None:
    notes = tmp_path / "notes"
    notes.mkdir()
    template = notes / "_index.qmd"
    source = (
        b"---\ntitle: prompt # keep\nauthor: lowkeylabs\n"
        b"categories: [prompt]\ndescription: prompt\n---\n\nBody\r\n"
    )
    template.write_bytes(source)
    answers = iter(["", "UV, Copper", ""])
    document = prompt_note(tmp_path, "New Note", ask=lambda _: next(answers))
    assert document.parent.name == "new-note"
    assert read_frontmatter(document) == {
        "title": "New Note",
        "author": "lowkeylabs",
        "categories": ["UV", "Copper"],
        "description": None,
    }
    assert b'title: "New Note"' in document.read_bytes()
    assert b"author: lowkeylabs" in document.read_bytes()
    assert b'"UV"' in document.read_bytes()
    assert b'"Copper"' in document.read_bytes()
    assert b"# keep" in document.read_bytes()
    assert document.read_bytes().endswith(b"\n\nBody\r\n")
    assert template.read_bytes() == source


def test_cancel(tmp_path: Path) -> None:
    notes = tmp_path / "notes"
    notes.mkdir()
    (notes / "_index.qmd").write_text("---\ntitle: prompt\n---\n")

    def cancel(_: str) -> str:
        raise KeyboardInterrupt

    with pytest.raises(KeyboardInterrupt):
        prompt_note(tmp_path, "Example", ask=cancel)
    assert not (notes / "example").exists()


def test_category_selection(tmp_path: Path) -> None:
    notes = tmp_path / "notes"
    notes.mkdir()
    (notes / "_index.qmd").write_text("---\ntitle: prompt\ncategories: [prompt]\n---\n")
    existing = create_note(tmp_path, "Existing")
    existing.write_text("---\ntitle: Existing\ncategories: [Copper, UV]\n---\n")
    answers = iter(["Revised", "2, copper, New, UV"])
    document = prompt_note(tmp_path, "New", ask=lambda _: next(answers))
    assert read_frontmatter(document)["categories"] == ["UV", "Copper", "New"]
    assert document.parent.name == "new"


@pytest.mark.parametrize("answer", ["true", "2026-12-08", "a: b", 'He said "yes"'])
def test_prompted_strings_are_double_quoted(tmp_path: Path, answer: str) -> None:
    notes = tmp_path / "notes"
    notes.mkdir()
    (notes / "_index.qmd").write_text(
        '---\ntitle: "prompt"\ndescription: prompt\n# image: "image.png"\n---\n'
    )
    answers = iter(["", answer])
    document = prompt_note(tmp_path, "Example", ask=lambda _: next(answers))
    assert read_frontmatter(document)["description"] == answer
    assert 'description: "' in document.read_text()
    assert '# image: "image.png"' in document.read_text()
