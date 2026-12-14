"""Project and canvas presentation contracts."""

from pathlib import Path
from shutil import copyfile

from lowkey_studies.xs_presentation import XSResult, canvas_header, project_header
from lowkey_xs import Canvas, Metadata, Project, extract_project


def test_project_header_escapes_native_text() -> None:
    project = Project(
        Metadata({}, "v2", {}, {"note": "<script>\nSecond line"}, {}, None),
        {"extName": "X1 & M2"},
        (),
        (),
    )
    result = XSResult("<example>.xs", project)
    markup = project_header(result)
    assert "&lt;example&gt;.xs" in markup
    assert "X1 &amp; M2" in markup
    assert "&lt;script&gt;" in markup
    assert "Second line" in markup
    assert "<script>" not in markup
    assert "Second line" not in project_header(result, show_notes=False)


def test_missing_project_information() -> None:
    project = Project(Metadata({}, "v2", {}, {}, {}, None), {}, (), ())
    markup = project_header(XSResult("empty.xs", project))
    assert "empty.xs" in markup
    assert "Equipment" not in markup
    assert "Project notes" not in markup
    assert "Unavailable" in project_header(XSResult("bad.xs", None, "Unavailable"))


def test_canvas_header() -> None:
    canvas = Canvas(
        "c",
        {"title": "Front <side>"},
        (),
        "LASER_PLANE",
        {},
        {"id": 7, "name": {"en": "Wood & cork", "fr": "Bois"}},
        (),
        (),
        (),
    )
    markup = canvas_header(canvas, 1)
    assert "Front &lt;side&gt;" in markup
    assert "Wood &amp; cork" in markup
    assert "LASER_PLANE" in markup
    assert "Bois" not in markup


def test_canvas_fallbacks() -> None:
    canvas = Canvas("c", {}, (), "INNER_LASER", {}, {"id": 7}, (), (), ())
    markup = canvas_header(canvas, 2)
    assert "Canvas 2" in markup
    assert "ID: 7" in markup
    assert "INNER_LASER" in markup
    unknown = Canvas("c", {}, (), "LASER_PLANE", {}, {}, (), (), ())
    assert "Material" not in canvas_header(unknown, 1)


def test_native_headers(tmp_path: Path) -> None:
    path = tmp_path / "native.xs"
    copyfile(Path(__file__).parent / "assets" / "test-x1-multi.xs", path)
    before = path.read_bytes()
    project = extract_project(path)
    assert "native.xs" in project_header(XSResult(path.name, project))
    headers = [canvas_header(c, i) for i, c in enumerate(project.canvases, 1)]
    assert any("Brown PU Leather" in header for header in headers)
    assert path.read_bytes() == before
