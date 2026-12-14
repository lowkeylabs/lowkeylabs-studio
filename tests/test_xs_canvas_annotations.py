"""Canvas annotations use project-owned names and existing image resource IDs."""

from pathlib import Path
from shutil import copyfile

from lowkey_studies.xs_viewer import xs_viewer


def test_canvas_notes_and_multiple_images(tmp_path: Path) -> None:
    source = Path(__file__).parent / "assets" / "tk-shield.xs"
    copyfile(source, tmp_path / "tk-shield.xs")
    (tmp_path / "process.png").write_bytes(b"photo one")
    (tmp_path / "finished.jpg").write_bytes(b"photo two")
    metadata = {
        "studio-resources": [
            {
                "id": 2,
                "type": "project",
                "filename": "tk-shield.xs",
                "canvases": [
                    {
                        "name": "Coaster",
                        "notes": "First pass <review>\nSecond pass",
                        "images": [4, 5],
                    }
                ],
            },
            {"id": 4, "type": "image", "filename": "process.png", "title": "Process"},
            {"id": 5, "type": "image", "filename": "finished.jpg", "title": "Finished"},
        ]
    }
    before = (tmp_path / "tk-shield.xs").read_bytes()
    output = xs_viewer(metadata, tmp_path / "index.qmd", {})
    assert "Studio notes:" in output
    assert "First pass &lt;review&gt;" in output
    assert "Second pass" in output
    assert "process.png" in output
    assert "finished.jpg" in output
    assert output.index("<h4>Coaster</h4>") < output.index("Studio notes:")
    assert output.index("Studio notes:") < output.index("process.png")
    assert output.count(".lightbox") == 2
    assert (tmp_path / "tk-shield.xs").read_bytes() == before


def test_unresolved_and_missing_images_diagnostic(tmp_path: Path) -> None:
    source = Path(__file__).parent / "assets" / "tk-shield.xs"
    copyfile(source, tmp_path / "tk-shield.xs")
    metadata = {
        "studio-resources": [
            {
                "id": 2,
                "type": "project",
                "filename": "tk-shield.xs",
                "canvases": [
                    {"name": "Coaster", "images": [999]},
                    {"name": "Renamed canvas", "notes": "orphan"},
                ],
            }
        ]
    }
    normal = xs_viewer(metadata, tmp_path / "index.qmd", {})
    assert "Canvas image 999 unavailable" not in normal
    assert "orphan" not in normal
    diagnostic = xs_viewer(metadata, tmp_path / "index.qmd", {"mode": "diagnostic"})
    assert "Canvas image 999 unavailable" in diagnostic
    assert "Unresolved canvas association: Renamed canvas" in diagnostic


def test_duplicate_canvas_metadata_is_not_assigned(tmp_path: Path) -> None:
    source = Path(__file__).parent / "assets" / "tk-shield.xs"
    copyfile(source, tmp_path / "tk-shield.xs")
    metadata = {
        "studio-resources": [
            {
                "type": "project",
                "filename": "tk-shield.xs",
                "canvases": [
                    {"name": "Coaster", "notes": "first"},
                    {"name": "Coaster", "notes": "second"},
                ],
            }
        ]
    }
    output = xs_viewer(metadata, tmp_path / "index.qmd", {"mode": "diagnostic"})
    assert "Ambiguous canvas association: Coaster" in output
    assert "Studio notes:" not in output
