"""Author-facing capture summaries and configured category prompts."""

from datetime import datetime
from pathlib import Path

import click
import pytest

from lowkey_studies.creation_policy import create_interactive
from lowkey_studies.frontmatter import read_frontmatter


@pytest.mark.parametrize("cancel", [False, True])
def test_image_summary(tmp_path: Path, cancel: bool) -> None:
    notebook = tmp_path / "notebook"
    notes = notebook / "notes"
    notes.mkdir(parents=True)
    (notes / "_index.qmd").write_text(
        "---\n{}\n---\nPrivate template body\n", encoding="utf-8"
    )
    (tmp_path / "studio.toml").write_text(
        '[metadata.creation]\nprompt-fields = ["title", "categories"]\n',
        encoding="utf-8",
    )
    photo = tmp_path / "20261209-copper.jpg"
    photo.write_bytes(b"image bytes")
    messages: list[str] = []
    questions: list[str] = []
    answers = iter(["", "Study, Copper", "cancel" if cancel else ""])

    def ask(question: str) -> str:
        questions.append(question)
        return next(answers)

    def capture() -> Path:
        return create_interactive(
            notebook,
            now=datetime(2026, 12, 11),
            explicit_image=photo,
            ask=ask,
            show=messages.append,
        )

    if cancel:
        with pytest.raises(click.Abort):
            capture()
        assert not (notes / "copper").exists()
    else:
        document = capture()
        metadata = read_frontmatter(document)
        assert metadata["categories"] == ["Study", "Copper"]
        assert metadata["image"] == photo.name
        assert (document.parent / photo.name).read_bytes() == photo.read_bytes()
    assert questions == [
        "Title [Copper]: ",
        "Categories (comma-separated names or IDs): ",
        "Create or cancel [create]: ",
    ]
    assert "Proposed Notebook entry" in messages
    assert "Title: Copper" in messages
    assert "Date: 2026-12-09" in messages
    assert "Categories: Study, Copper" in messages
    assert f"Image: {photo.name}" in messages
    assert "Resources: 1 in Studio collection" in messages
    assert not any("Private template body" in message for message in messages)
    assert not any("---" in message for message in messages)


@pytest.mark.parametrize("image_first", [False, True])
@pytest.mark.parametrize("decision", ["create", "cancel", "occupied"])
def test_collision_summary(tmp_path: Path, image_first: bool, decision: str) -> None:
    notebook = tmp_path / "notebook"
    notes = notebook / "notes"
    notes.mkdir(parents=True)
    (notes / "_index.qmd").write_text("---\n{}\n---\n")
    existing = notes / "copper"
    existing.mkdir()
    original = existing / "index.qmd"
    original.write_bytes(b"---\ntitle: Copper\n---\nOriginal\n")
    before = original.read_bytes()
    target = notes / "copper-1"
    photo = tmp_path / "copper.jpg"
    photo.write_bytes(b"image bytes")
    messages: list[str] = []

    def ask(question: str) -> str:
        if question.startswith("Get image?"):
            return "n"
        assert question.startswith("Create or cancel")
        assert f"Location: {target}" in messages
        if decision == "occupied":
            target.mkdir()
            (target / "sentinel").write_bytes(b"occupied after preview")
        return "cancel" if decision == "cancel" else "create"

    def capture() -> Path:
        return create_interactive(
            notebook,
            "Copper",
            explicit_image=photo if image_first else None,
            ask=ask,
            show=messages.append,
        )

    if decision == "cancel":
        with pytest.raises(click.Abort):
            capture()
        assert not target.exists()
    elif decision == "occupied":
        with pytest.raises(FileExistsError):
            capture()
        assert (target / "sentinel").read_bytes() == b"occupied after preview"
        assert not (notes / "copper-2").exists()
    else:
        document = capture()
        assert document == target / "index.qmd"
        assert read_frontmatter(document)["title"] == "Copper"
    assert original.read_bytes() == before
    assert not list(notes.glob(".lks-new-*"))
