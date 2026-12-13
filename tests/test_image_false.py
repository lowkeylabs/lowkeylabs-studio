"""Regression coverage for explicit representative-image suppression."""

from pathlib import Path

from lowkey_studies.config_loader import load_config
from lowkey_studies.creation_policy import create_interactive
from lowkey_studies.frontmatter import read_frontmatter
from lowkey_studies.repair_arguments import assignments
from lowkey_studies.resource_association import associate_resources


def test_capture_without_image(tmp_path: Path) -> None:
    notes = tmp_path / "notebook/notes"
    notes.mkdir(parents=True)
    (notes / "_index.qmd").write_text("---\n{}\n---\n")
    answers = iter(("n", ""))
    document = create_interactive(notes.parent, "Copper", ask=lambda _: next(answers))
    assert read_frontmatter(document)["image"] is False


def test_default_repair_preserves_existing_image(tmp_path: Path) -> None:
    document = tmp_path / "index.qmd"
    for source, expected in (
        ("{}", {"image": False}),
        ("image: photo.png", {}),
        ("image: false", {}),
    ):
        document.write_text(f"---\n{source}\n---\n")
        assert assignments(("image-default=false",), tmp_path) == expected
    assert assignments(("image=false",), tmp_path) == {"image": False}


def test_acquisition_replaces_false(tmp_path: Path) -> None:
    source = b"---\nimage: false\n---\n"
    updated = associate_resources(
        source, ("photo.png",), load_config(tmp_path), collection="image"
    )
    document = tmp_path / "index.qmd"
    document.write_bytes(updated)
    assert read_frontmatter(document)["image"] == "photo.png"
