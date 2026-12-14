"""Actual Quarto publication of the shared XS viewer in an isolated website."""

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
    def __init__(self, path: Path) -> None:
        super().__init__()
        self.links: list[str] = []
        self.tags: list[str] = []
        self.text: list[str] = []
        self.feed(path.read_text(encoding="utf-8"))
        self.close()

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        self.tags.append(tag)
        if tag == "a" and (href := dict(attrs).get("href")):
            self.links.append(href)

    def handle_data(self, data: str) -> None:
        self.text.append(data)


@pytest.mark.slow
def test_xs_publication(tmp_path: Path) -> None:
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
    fixture = ROOT / "tests/assets/test-x1-multi.xs"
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
        text = " ".join(page.text)
        assert "Authored observations." in text
        assert "Project files" in text
        assert "sample project.xs" in [unquote(urlsplit(x).path) for x in page.links]
        assert (folder / "sample project.xs").read_bytes() == original
        assert (folder / "broken.XS").read_bytes() == b"invalid archive"
        assert not (folder / "missing.xs").exists()
        assert ("XS viewer" in text) == (kind != "hidden")
        assert ("Invalid or unreadable XS project" in text) == (kind == "diagnostic")
        assert ("Local XS file unavailable" in text) == (kind == "diagnostic")
        if kind != "hidden":
            assert "Saved fabrication configuration" in text
            assert page.tags.count("table") >= sum(
                bool(canvas.configurations) for canvas in project.canvases
            )
        if kind == "no-notes":
            assert "Project notes:" not in text
        elif kind != "hidden" and project.metadata.notes.get("note"):
            assert "Project notes:" in text
    for path, content in before.items():
        assert path.read_bytes() == content, path
    assert config.read_bytes() == config_before
    assert fixture.read_bytes() == original
