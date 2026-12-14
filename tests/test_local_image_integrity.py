from pathlib import Path

import pytest

from lowkey_studies.cli_edit import page, update_document
from lowkey_studies.config_loader import load_config
from lowkey_studies.metadata_audit import audit_entry
from lowkey_studies.metadata_policy import DEFAULT
from lowkey_studies.notebook import NotebookEntry
from lowkey_studies.presentation import locator

URL = "https://example.com/a.png"


def test_local_image_precedence(tmp_path: Path) -> None:
    host = tmp_path / "index.qmd"
    resource = {"type": "image", "filename": "a.png", "url": URL}
    assert locator(resource, host) is None
    (tmp_path / "a.png").write_bytes(b"image")
    assert locator(resource, host) == "a.png"
    assert locator({"type": "video", "url": URL}, host) == URL
    result = page(host, {"studio-resources": [resource]}, "token")
    assert b"Filename (read-only):" in result
    assert b'data-filename="a.png"' in result
    assert URL.encode() in result


@pytest.mark.parametrize("image", [URL, "missing.png", "../a.png"])
def test_invalid_page_image(tmp_path: Path, image: str) -> None:
    with pytest.raises(ValueError, match="existing local file"):
        update_document(
            b"---\ntitle: Example\n---\nBody\n",
            {"entry": {"image": image}},
            folder=tmp_path,
        )


def test_audit_missing_local_image(tmp_path: Path) -> None:
    entry = NotebookEntry(
        Path("a"),
        {
            "image": URL,
            "studio-resources": [{"id": 1, "type": "image", "url": URL}],
        },
    )
    findings = audit_entry(entry, tmp_path, DEFAULT, load_config(tmp_path))
    assert any(f.field == "image" and f.severity == "resource" for f in findings)
    assert any(f.field == "studio-resources[1]" for f in findings)
