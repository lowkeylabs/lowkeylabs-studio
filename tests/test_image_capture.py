"""Filename hints and integrated image-first creation."""

from datetime import datetime
from pathlib import Path

import click
import pytest
from click.testing import CliRunner

from lowkey_studies import cli as cli_module
from lowkey_studies.creation_policy import create_interactive
from lowkey_studies.frontmatter import read_frontmatter
from lowkey_studies.image_capture import image_hints


@pytest.mark.parametrize(
    ("filename", "title", "date"),
    [
        ("acrylic-bitmap.jpg", "Acrylic bitmap", None),
        ("20261209-copper-test.jpg", "Copper test", "2026-12-09"),
        ("2026-12-08-acrylic.jpg", "Acrylic", "2026-12-08"),
        ("IMG_20261207_143025.jpg", None, "2026-12-07"),
        ("PXL_20261206_152030123.jpg", None, "2026-12-06"),
        ("DSC_1234.jpg", None, None),
        ("IMG_20260230_143025.jpg", None, None),
    ],
)
def test_filename_hints(filename: str, title: str | None, date: str | None) -> None:
    assert image_hints(Path(filename)) == (title, date)


def _setup(root: Path, filename: str) -> tuple[Path, Path]:
    notebook = root / "notebook"
    notes = notebook / "notes"
    notes.mkdir(parents=True)
    (notes / "_index.qmd").write_text("---\n{}\n---\nBody\n", encoding="utf-8")
    camera = root / "camera"
    camera.mkdir()
    photo = camera / filename
    photo.write_bytes(b"original image bytes")
    return notebook, photo


def test_image_first_cli(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    notebook, photo = _setup(tmp_path, "20261209-copper-test.jpg")

    def select(directory: Path, *, multiple: bool) -> tuple[Path, ...]:
        assert directory == photo.parent
        assert not multiple
        return (photo,)

    monkeypatch.setattr(cli_module, "select_files", select)
    result = CliRunner().invoke(
        cli_module.cli,
        [
            "--repository-root",
            str(tmp_path),
            "--new",
            "--source=./camera",
            "--select=image",
        ],
        input="Copper engraving\n\n",
    )
    assert result.exit_code == 0, (result.output, result.exception)
    assert "Title [Copper test]" in result.output
    assert "Image-alt" not in result.output
    entry = notebook / "notes/copper-engraving"
    metadata = read_frontmatter(entry / "index.qmd")
    assert metadata["title"] == "Copper engraving"
    assert metadata["date"] == "2026-12-09"
    assert metadata["image"] == photo.name
    assert metadata["image-alt"] == "Copper engraving"
    assert metadata["studio-resources"] == [
        {
            "id": 1,
            "type": "image",
            "filename": photo.name,
            "title": "Copper engraving",
        }
    ]
    assert (entry / photo.name).read_bytes() == photo.read_bytes()
    assert {path.name for path in entry.iterdir()} == {"index.qmd", photo.name}


def test_image_first_cancel_and_collision(tmp_path: Path) -> None:
    notebook, photo = _setup(tmp_path, "copper.jpg")
    now = datetime(2026, 12, 11)
    answers = iter(["", "cancel"])
    with pytest.raises(click.Abort):
        create_interactive(
            notebook, now=now, explicit_image=photo, ask=lambda _: next(answers)
        )
    assert not (notebook / "notes/copper").exists()
    document = create_interactive(
        notebook, now=now, explicit_image=photo, ask=lambda _: ""
    )
    assert read_frontmatter(document)["date"] == "2026-12-11"
    before = document.read_bytes()
    second = create_interactive(
        notebook, now=now, explicit_image=photo, ask=lambda _: ""
    )
    assert second.parent.name == "copper-1"
    assert read_frontmatter(second) == read_frontmatter(document)
    assert (second.parent / photo.name).read_bytes() == photo.read_bytes()
    assert document.read_bytes() == before
