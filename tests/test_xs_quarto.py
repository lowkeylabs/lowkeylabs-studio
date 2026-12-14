"""End-to-end Quarto acceptance for XS publication, not presentation copy."""

import os
import shutil
import subprocess
import sys
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlsplit

import pytest

from lowkey_xs import extract_project

ROOT = Path(__file__).resolve().parents[1]


class Page(HTMLParser):
    """Capture semantic XS containers without depending on headings or table columns."""

    def __init__(self, path: Path) -> None:
        super().__init__()
        self.links: list[str] = []
        self.text: list[str] = []
        self.viewer_projects: list[str] = []
        self.canvas_text: list[str] = []
        self.canvas_tables: list[int] = []
        self._project_depth = 0
        self._canvas_depth = 0
        self._depth = 0
        self._canvas_table_count = 0
        self.feed(path.read_text(encoding="utf-8"))
        self.close()

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        attributes = dict(attrs)
        if tag == "a" and (href := attributes.get("href")):
            self.links.append(href)
        if (
            tag == "div"
            and "studio-xs-project" in (attributes.get("class") or "").split()
        ):
            self._project_depth = self._depth + 1
            self.viewer_projects.append("")
        if (
            tag == "section"
            and "studio-xs-canvas" in (attributes.get("class") or "").split()
        ):
            self._canvas_depth = self._depth + 1
            self.canvas_text.append("")
            self._canvas_table_count = 0
        if tag == "table" and self._canvas_depth:
            self._canvas_table_count += 1
        if tag not in {
            "area",
            "base",
            "br",
            "col",
            "embed",
            "hr",
            "img",
            "input",
            "link",
            "meta",
            "param",
            "source",
            "track",
            "wbr",
        }:
            self._depth += 1

    def handle_startendtag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        self.handle_starttag(tag, attrs)
        if tag not in {
            "area",
            "base",
            "br",
            "col",
            "embed",
            "hr",
            "img",
            "input",
            "link",
            "meta",
            "param",
            "source",
            "track",
            "wbr",
        }:
            self.handle_endtag(tag)

    def handle_data(self, data: str) -> None:
        self.text.append(data)
        if self._project_depth:
            self.viewer_projects[-1] += data
        if self._canvas_depth:
            self.canvas_text[-1] += data

    def handle_endtag(self, tag: str) -> None:
        if self._canvas_depth and self._depth == self._canvas_depth:
            self.canvas_tables.append(self._canvas_table_count)
            self._canvas_depth = 0
        if self._project_depth and self._depth == self._project_depth:
            self._project_depth = 0
        self._depth = max(0, self._depth - 1)


@pytest.mark.slow
@pytest.mark.parametrize("fixture_name", ["test-x1-multi.xs", "tk-shield.xs"])
def test_xs_publication(tmp_path: Path, fixture_name: str) -> None:
    quarto = shutil.which("quarto")
    assert quarto is not None, "Quarto is required for integrated acceptance"
    config = tmp_path / "_quarto.yml"
    config.write_text(
        "project:\n  type: website\n  output-dir: docs\n"
        '  render: ["notebook/**/index.qmd"]\n'
        '  resources: ["notebook/**/*.xs", "notebook/**/*.XS"]\n'
        "website:\n  title: Acceptance\nformat: html\n",
        encoding="utf-8",
    )
    notebook = tmp_path / "notebook"
    notebook.mkdir()
    shutil.copyfile(ROOT / "notebook/_template.qmd", notebook / "_template.qmd")
    fixture = ROOT / "tests/assets" / fixture_name
    original = fixture.read_bytes()
    project = extract_project(fixture)
    assert project.canvases
    for kind in ("normal", "hidden", "no-notes", "diagnostic"):
        folder = notebook / kind
        folder.mkdir()
        (folder / "sample project.xs").write_bytes(original)
        (folder / "broken.XS").write_bytes(b"invalid archive")
        options = {
            "normal": "",
            "hidden": "    xs-viewer:\n      enabled: false\n",
            "no-notes": "    xs-viewer:\n      show-notes: false\n",
            "diagnostic": "",
        }[kind]
        mode = "diagnostic" if kind == "diagnostic" else "normal"
        settings = f"studio-presentation:\n  mode: {mode}\n"
        if options:
            settings += "  sections:\n" + options
        (folder / "index.qmd").write_text(
            f"---\ntitle: Acceptance {kind}\n{settings}"
            "studio-resources:\n"
            "- id: 1\n  type: project\n  filename: sample project.xs\n"
            "- id: 2\n  type: project\n  filename: broken.XS\n"
            "- id: 3\n  type: project\n  filename: missing.xs\n"
            "---\n\nAuthored observations.\n\n"
            "{{< include ../_template.qmd >}}\n",
            encoding="utf-8",
        )
    before = {p: p.read_bytes() for p in notebook.rglob("*") if p.is_file()}
    config_before = config.read_bytes()
    result = subprocess.run(
        [quarto, "render"],
        cwd=tmp_path,
        env={**os.environ, "QUARTO_PYTHON": sys.executable},
        capture_output=True,
        text=True,
        timeout=300,
        check=False,
    )
    assert result.returncode == 0, result.stdout + result.stderr

    for kind in ("normal", "hidden", "no-notes", "diagnostic"):
        folder = tmp_path / "docs/notebook" / kind
        page = Page(folder / "index.html")
        body = " ".join(page.text)
        assert "Authored observations." in body
        assert "sample project.xs" in [unquote(urlsplit(x).path) for x in page.links]
        assert (folder / "sample project.xs").read_bytes() == original
        assert (folder / "broken.XS").read_bytes() == b"invalid archive"
        assert not (folder / "missing.xs").exists()

        if kind == "hidden":
            assert not page.viewer_projects
            assert not page.canvas_text
            continue

        expected_projects = 3 if kind == "diagnostic" else 1
        assert len(page.viewer_projects) == expected_projects
        assert len(page.canvas_text) == len(project.canvases)
        for number, canvas in enumerate(project.canvases, 1):
            title = canvas.raw.get("title")
            if not isinstance(title, str) or not title.strip():
                title = f"Canvas {number}"
            assert title in page.canvas_text[number - 1]
            if canvas.configurations:
                assert page.canvas_tables[number - 1] >= 1
        if kind == "diagnostic":
            # Invalid and missing projects are reported, without exposing local paths.
            assert any("broken.XS" in p for p in page.viewer_projects)
            assert any("missing.xs" in p for p in page.viewer_projects)
            assert str(tmp_path) not in " ".join(page.viewer_projects)
        if kind == "no-notes":
            assert "Project notes:" not in " ".join(page.viewer_projects)
        elif project.metadata.notes.get("note"):
            assert "Project notes:" in " ".join(page.viewer_projects)

    for path, content in before.items():
        assert path.read_bytes() == content, path
    assert config.read_bytes() == config_before
    assert fixture.read_bytes() == original
