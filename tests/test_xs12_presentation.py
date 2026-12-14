"""Regression contracts for XS.12 canvas notes and image ownership."""

from pathlib import Path
from shutil import copyfile

from lowkey_studies.xs_viewer import associated_image_ids, xs_viewer


def test_canvas_notes_and_image_exclusion(tmp_path: Path) -> None:
    fixture = Path(__file__).parent / "assets" / "tk-shield.xs"
    copyfile(fixture, tmp_path / "tk-shield.xs")
    (tmp_path / "logo.png").write_bytes(b"image")
    host = tmp_path / "index.qmd"
    metadata: dict[str, object] = {
        "studio-resources": [
            {"id": 1, "filename": "logo.png", "title": "Logo", "type": "image"},
            {
                "id": 2,
                "filename": "tk-shield.xs",
                "type": "project",
                "canvases": [
                    {"name": "Sticker", "notes": "Printed first.", "images": [1]}
                ],
            },
        ]
    }
    # A valid image must be resolvable by local_image, not just a file on disk.
    # PNG magic plus IHDR is enough for the resource locator's format validation.
    from base64 import b64decode

    (tmp_path / "logo.png").write_bytes(
        b64decode(
            "iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAQAAAC1HAwCAAAAC0lEQVR42mP8/x8AAwMCAO+jJZkAAAAASUVORK5CYII="
        )
    )
    output = xs_viewer(metadata, host, {})
    sticker = output.split('<section class="studio-xs-canvas">', 1)[1].split(
        "</div></section>", 1
    )[0]
    assert sticker.index("Material:") < sticker.index("Studio notes:")
    assert "Printed first." in sticker
    assert "Associated images" in output
    assert associated_image_ids(metadata, host) == {1}
    project = metadata["studio-resources"]
    assert isinstance(project, list)
    assert project[1]["canvases"][0]["images"] == [1]


def test_unresolved_canvas_does_not_hide_image(tmp_path: Path) -> None:
    fixture = Path(__file__).parent / "assets" / "tk-shield.xs"
    copyfile(fixture, tmp_path / "tk-shield.xs")
    metadata = {
        "studio-resources": [
            {"id": 1, "filename": "logo.png", "type": "image"},
            {
                "id": 2,
                "filename": "tk-shield.xs",
                "type": "project",
                "canvases": [{"name": "Misspelled Sticker", "images": [1]}],
            },
        ]
    }
    assert associated_image_ids(metadata, tmp_path / "index.qmd") == set()
