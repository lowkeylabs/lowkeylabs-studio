from pathlib import Path

import pytest

from lowkey_studies.cli_edit import page, update_document


def test_edit_preserves_body_and_custom_metadata() -> None:
    source = (b"---\ntitle: Old\ncustom: [1, 2]\nstudio-resources:\n"
            b"- id: 1\n  type: image\n  filename: a.png\n---\nBody\n")
    updated = update_document(source, {"entry": {"description": "New"},
                                       "resources": {"0": {"note": "Detail"}}})
    assert updated.endswith(b"---\nBody\n")
    assert b"custom:" in updated
    assert b"filename: a.png" in updated
    assert b"Detail" in updated
    assert update_document(source, {}) == source


def test_additional_cannot_replace_title() -> None:
    with pytest.raises(ValueError, match="conflicts"):
        update_document(
            b"---\ntitle: Old\n---\n", {"entry": {"additional": "title: New"}})


def test_page_escapes_text_and_displays_missing_fields(tmp_path: Path) -> None:
    result = page(tmp_path / "index.qmd", {"title": "<script>"}, "token")
    assert b"&lt;script&gt;" in result
    assert b'data-key="abstract"' in result
    assert b'data-key="additional"' in result
