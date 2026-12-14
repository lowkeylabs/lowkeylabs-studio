from pathlib import Path

import pytest

from lowkey_studies.cli_edit import page, update_document


def test_edit_preserves_body_and_custom_metadata() -> None:
    source = (
        b"---\ntitle: Old\ncustom: [1, 2]\n"
        b"studio-resources:\n- id: 1\n  type: image\n  "
        b"filename: a.png\n---\nBody\n"
    )
    updated = update_document(
        source,
        {"entry": {"description": "New"}, "resources": {"0": {"note": "Detail"}}},
    )
    assert updated.endswith(b"---\nBody\n")
    assert b"custom:" in updated
    assert b"filename: a.png" in updated
    assert b"Detail" in updated
    assert update_document(source, {}) == source


def test_additional_cannot_replace_title() -> None:
    with pytest.raises(ValueError, match="conflicts"):
        update_document(
            b"---\ntitle: Old\n---\n", {"entry": {"additional": "title: New"}}
        )


def test_page_escapes_text_and_displays_missing_fields(tmp_path: Path) -> None:
    result = page(tmp_path / "index.qmd", {"title": "<script>"}, "token")
    assert b"&lt;script&gt;" in result
    assert b'data-key="abstract"' in result
    assert b'data-key="additional"' in result


def test_video_previews_and_resource_ids(tmp_path: Path) -> None:
    (tmp_path / "photo.png").write_bytes(b"fixture")
    result = page(
        tmp_path / "index.qmd",
        {
            "studio-resources": [
                {"id": 9, "type": "video", "url": "https://youtu.be/DXrtBs9qGRs"},
                {"id": 12, "type": "video", "filename": "clip.mp4"},
                {"id": 15, "type": "video", "url": "https://example.com/video"},
                {"id": 16, "type": "image", "filename": "photo.png"},
            ]
        },
        "token",
    )
    assert b"Resource ID: 9" in result
    assert b"Resource ID: 12" in result
    assert b'data-key="id"' not in result
    assert b"https://www.youtube-nocookie.com/embed/DXrtBs9qGRs" in result
    assert b'<video controls preload="metadata" src="/video/1">' in result
    assert b'href="https://example.com/video"' in result
    assert b'<img src="/image/3"' in result


def test_untrusted_video_not_embedded(tmp_path: Path) -> None:
    result = page(
        tmp_path / "index.qmd",
        {
            "studio-resources": [
                {
                    "id": 1,
                    "type": "video",
                    "url": "https://youtube.com.example.org/watch?v=DXrtBs9qGRs",
                },
                {"id": 2, "type": "video", "url": "javascript:alert(1)"},
            ]
        },
        "token",
    )
    assert b"<iframe" not in result
    assert b"Video unavailable" in result
    assert b'href="javascript:' not in result
