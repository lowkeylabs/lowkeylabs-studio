from pathlib import Path

from lowkey_studies.cli_edit import page, update_document


def test_page_image_controls(tmp_path: Path) -> None:
    (tmp_path / "a.png").write_bytes(b"image")
    result = page(
        tmp_path / "index.qmd",
        {
            "studio-resources": [
                {"id": 1, "type": "image", "filename": "a.png"},
                {"id": 2, "type": "image", "filename": "missing.png"},
                {"id": 3, "type": "video", "filename": "clip.mp4"},
            ]
        },
        "token",
    )
    assert result.count(b'class="page-image"') == 1
    assert b'data-index="0" data-filename="a.png"' in result
    assert result.count(b'class="save"') == 2
    assert b"button.onclick = save" in result


def test_page_image_save_preserves_resources(tmp_path: Path) -> None:
    (tmp_path / "a.png").write_bytes(b"image")
    source = (
        b"---\ntitle: Example\nstudio-resources:\n"
        b"- id: 1\n  type: image\n  filename: a.png\n---\nBody\n"
    )
    result = update_document(
        source,
        {
            "entry": {
                "image": "a.png",
                "image-alt": "Example image",
            }
        },
        folder=tmp_path,
    )
    assert b'image: "a.png"' in result
    assert b'image-alt: "Example image"' in result
    assert b"filename: a.png" in result
    assert result.endswith(b"---\nBody\n")
