from pathlib import Path

from lowkey_xs import extract_project


def test_extract(xs_path: Path) -> None:
    path = xs_path
    before = path.read_bytes()
    project = extract_project(path)
    assert project.metadata.cover == b"preview"
    assert project.metadata.notes["noteAutoPopup"] is True
    canvas = project.canvases[0]
    assert canvas.excluded_ids == ("b", "c")
    assert canvas.material == {"id": 7}
    assert [
        (c.technology, c.values["power"], c.display_ids) for c in canvas.configurations
    ] == [("uv", 30, ("a",)), ("co2", 1, ("d",))]
    assert len(canvas.diagnostics) == 1
    assert path.read_bytes() == before
