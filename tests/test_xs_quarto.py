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
        self.rows: list[list[str]] = []
        self._row: list[str] | None = None
        self._cell: list[str] | None = None
        self.feed(path.read_text(encoding="utf-8"))
        self.close()

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        self.tags.append(tag)
        if tag == "tr":
            self._row = []
        if tag in {"td", "th"} and self._row is not None:
            self._cell = []
        if tag == "a" and (href := dict(attrs).get("href")):
            self.links.append(href)

    def handle_data(self, data: str) -> None:
        self.text.append(data)
        if self._cell is not None:
            self._cell.append(data)

    def handle_endtag(self, tag: str) -> None:
        if tag in {"td", "th"} and self._cell is not None:
            if self._row is not None:
                self._row.append("".join(self._cell).strip())
            self._cell = None
        if tag == "tr" and self._row is not None:
            self.rows.append(self._row)
            self._row = None

    def processing_rows(self) -> list[dict[str, str]]:
        headings: list[str] = []
        rows: list[dict[str, str]] = []
        for row in self.rows:
            if row[:2] == ["State", "Objects"]:
                headings = row
            elif headings and row and row[0] in {"Enabled", "Ignored", "Hidden"}:
                rows.append(dict(zip(headings, row, strict=True)))
        return rows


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
        if fixture_name == "tk-shield.xs":
            _assert_shield(page, kind)
        if kind == "no-notes":
            assert "Project notes:" not in text
        elif kind != "hidden" and project.metadata.notes.get("note"):
            assert "Project notes:" in text
    for path, content in before.items():
        assert path.read_bytes() == content, path
    assert config.read_bytes() == config_before
    assert fixture.read_bytes() == original


def _assert_shield(page: Page, kind: str) -> None:
    rows = page.processing_rows()
    if kind == "hidden":
        assert not rows
        return
    text = " ".join(" ".join(page.text).split())
    for label in (
        "Sticker",
        "Coaster",
        "Advanced Glossy Photo Paper",
        "Round Cork Coasters",
        "Diode · 20 W — Cut",
        "Printer — Inkjet printing",
        "Diode · 10 W — Score",
        "Diode · 10 W — Engrave",
    ):
        assert label in text
    assert len(rows) == (5 if kind == "diagnostic" else 4)
    enabled = [row for row in rows if row["State"] == "Enabled"]
    assert {(row["Power (%)"], row["Speed (mm/s)"]) for row in enabled} == {
        ("70", "10"),
        ("14", "200"),
        ("16", "70"),
    }
    ignored = [row for row in rows if row["State"] == "Ignored"]
    assert len(ignored) == 1
    assert ignored[0]["Objects"] == "5"
    assert ignored[0]["Color density (%)"].removesuffix(" (?)") == "100"
    assert "Power (%)" not in ignored[0]
    hidden = [row for row in rows if row["State"] == "Hidden"]
    assert len(hidden) == (1 if kind == "diagnostic" else 0)
    if hidden:
        assert hidden[0]["Objects"] == "3"
        assert hidden[0]["Power (%)"] == "14"
    assert "processHead" not in text
    assert "powerCutoffType" not in text
