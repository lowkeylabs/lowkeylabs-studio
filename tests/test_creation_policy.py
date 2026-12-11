"""N5.6.6: minimal capture, explicit prompts, policy and staged publication."""

from datetime import datetime
from pathlib import Path

import click
import pytest

from lowkey_studies.creation_policy import create_interactive
from lowkey_studies.frontmatter import read_frontmatter

NOW = datetime(2026, 12, 11, 7, 30)


def _template(root: Path, content: str = "---\n{}\n---\nBody\n") -> Path:
    notebook = root / "notebook"
    notes = notebook / "notes"
    notes.mkdir(parents=True)
    (notes / "_index.qmd").write_text(content, encoding="utf-8")
    return notebook


def test_named_minimal_creation_skips_optional_metadata_prompts(tmp_path: Path) -> None:
    notebook = _template(tmp_path)
    questions: list[str] = []
    answers = iter(["n", ""])

    def ask(question: str) -> str:
        questions.append(question)
        return next(answers)

    document = create_interactive(notebook, "Copper", now=NOW, ask=ask)
    metadata = read_frontmatter(document)
    assert metadata["title"] == "Copper"
    assert metadata["author"] == "lowkeylabs"
    assert metadata["date"] == "2026-12-11"
    assert "categories" not in metadata
    assert "description" not in metadata
    assert questions == ["Get image? [Y/n]: ", "Create or cancel [create]: "]
    assert document.read_bytes().endswith(b"Body\n")


def test_unnamed_creation_prompts_for_required_title(tmp_path: Path) -> None:
    notebook = _template(tmp_path)
    questions: list[str] = []
    answers = iter(["Copper observations", "n", "create"])

    def ask(question: str) -> str:
        questions.append(question)
        return next(answers)

    document = create_interactive(notebook, now=NOW, ask=ask)
    assert document.parent.name == "note-20261211-073000"
    assert read_frontmatter(document)["title"] == "Copper observations"
    assert questions[0].startswith("Title")
    assert questions[1] == "Get image? [Y/n]: "


def test_explicit_template_fields_are_respected(tmp_path: Path) -> None:
    notebook = _template(
        tmp_path,
        "---\ntitle: prompt\ncategories: [prompt]\ndescription: prompt\n"
        "author: Studio Team\ncustom: retained\n---\nBody\n",
    )
    answers = iter(["Study", "A description", "n", ""])
    document = create_interactive(
        notebook, "Example", now=NOW, ask=lambda _: next(answers)
    )
    metadata = read_frontmatter(document)
    assert metadata["title"] == "Example"
    assert metadata["categories"] == ["Study"]
    assert metadata["description"] == "A description"
    assert metadata["author"] == "Studio Team"
    assert metadata["custom"] == "retained"


def test_configured_optional_creation_prompts(tmp_path: Path) -> None:
    notebook = _template(tmp_path)
    (tmp_path / "studio.toml").write_text(
        '[metadata.creation]\nprompt-fields = ["title", "categories", "description"]\n'
        '[metadata.creation.defaults]\ndate = "today"\n',
        encoding="utf-8",
    )
    answers = iter(["UV, Mat: Copper", "First pass", "n", ""])
    document = create_interactive(
        notebook, "Copper", now=NOW, ask=lambda _: next(answers)
    )
    metadata = read_frontmatter(document)
    assert metadata["categories"] == ["UV", "Mat: Copper"]
    assert metadata["description"] == "First pass"
    assert metadata["date"] == "2026-12-11"


def test_no_unexpected_list_prompt(tmp_path: Path) -> None:
    notebook = _template(tmp_path, "---\ntitle: prompt\ncustom: [prompt]\n---\n")
    with pytest.raises(ValueError, match="Unsupported list prompt marker"):
        create_interactive(notebook, "Example", now=NOW)
    assert not (notebook / "notes" / "example").exists()


def test_cancel_leaves_no_entry(tmp_path: Path) -> None:
    notebook = _template(tmp_path)
    with pytest.raises(click.Abort):
        create_interactive(
            notebook,
            "Example",
            now=NOW,
            ask=lambda question: "cancel" if question.startswith("Create or") else "n",
        )
    assert not (notebook / "notes" / "example").exists()


def test_image_yes_without_camera_is_nonfatal(tmp_path: Path) -> None:
    notebook = _template(tmp_path)
    messages: list[str] = []
    answers = iter(["", ""])
    document = create_interactive(
        notebook, "Copper", now=NOW, ask=lambda _: next(answers), show=messages.append
    )
    assert document.exists()
    assert any("Image selection unavailable" in m for m in messages)


def test_explicit_image_does_not_offer_second_dialog(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    notebook = _template(tmp_path)
    image = tmp_path / "selected.jpg"
    image.write_bytes(b"test image")
    questions: list[str] = []
    answers = iter(["Photograph", ""])

    def ask(question: str) -> str:
        questions.append(question)
        return next(answers)

    # Explicit-image acquisition itself is handled by the caller's staged
    # resource transaction; this test isolates the interaction contract.
    document = create_interactive(
        notebook,
        "Copper",
        now=NOW,
        ask=ask,
        explicit_image=image,
        prepare_entry=lambda staged: None,
    )
    assert document.exists()
    assert "Get image? [Y/n]: " not in questions
    assert any("Image-alt" in question for question in questions)
