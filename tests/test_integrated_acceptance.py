"""Integrated LKS and actual Quarto acceptance in isolated repositories."""

import base64
import os
import shutil
import subprocess
import sys
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlsplit

import pytest
from click.testing import CliRunner

from lowkey_studies import cli as cli_module
from lowkey_studies.frontmatter import read_frontmatter

ROOT = Path(__file__).resolve().parents[1]
PNG = base64.b64decode(
    "iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAIAAACQd1PeAAAADElEQVR4nGP4z8AA"
    "AAMBAQDJ/pLvAAAAAElFTkSuQmCC"
)


def write_text(path: Path, content: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content, encoding="utf-8")


def _snapshot(folder: Path) -> dict[str, bytes]:
    return {
        p.relative_to(folder).as_posix(): p.read_bytes()
        for p in folder.rglob("*")
        if p.is_file()
    }


def _run(root: Path, *args: str, answers: str = "", code: int = 0) -> str:
    result = CliRunner().invoke(
        cli_module.cli,
        ["--repository-root", str(root), *args],
        input=answers,
    )
    assert result.exit_code == code, (result.output, result.exception)
    return result.output


def test_capture_enrich_curate(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    notes = tmp_path / "notebook/notes"
    template = notes / "_index.qmd"
    write_text(template, "---\n{}\n---\n\n## Observations\n\nAuthored text.\n")
    original = template.read_bytes()
    _run(tmp_path, "--new", "Copper", answers="n\n\n")
    document = notes / "copper/index.qmd"
    metadata = read_frontmatter(document)
    assert metadata["title"] == "Copper"
    assert metadata["author"] == "lowkeylabs"
    assert metadata["date"]
    assert "description" not in metadata
    _run(tmp_path, "--new", "Cancelled", answers="n\ncancel\n", code=1)
    assert not (notes / "cancelled").exists()
    assert "notes/copper" in _run(tmp_path)
    assert "description" in _run(tmp_path, "1", "--audit").lower()
    before = document.read_bytes()
    repair = ("1", "--repair", "description=First observations")
    _run(tmp_path, *repair)
    assert document.read_bytes() == before
    _run(tmp_path, *repair, "--apply")
    assert read_frontmatter(document)["description"] == "First observations"
    camera = tmp_path / "camera"
    camera.mkdir()
    photo = camera / "photo.png"
    photo.write_bytes(PNG)

    def select(directory: Path, *, multiple: bool) -> tuple[Path, ...]:
        assert directory == camera
        return (photo,)

    monkeypatch.setattr(cli_module, "select_files", select)
    _run(tmp_path, "1", "--source=./camera")
    assert (document.parent / photo.name).read_bytes() == PNG
    assert read_frontmatter(document)["studio-resources"]
    _run(tmp_path, "1", "--normalize", "--apply")
    normalized = document.read_bytes()
    _run(tmp_path, "1", "--normalize", "--apply")
    assert document.read_bytes() == normalized
    assert normalized.endswith(b"\n## Observations\n\nAuthored text.\n")
    before_move = _snapshot(document.parent)
    (tmp_path / "notebook/studies").mkdir()
    move = ("--entry", "notes/copper", "--move", "studies")
    _run(tmp_path, *move)
    assert _snapshot(document.parent) == before_move
    _run(tmp_path, *move, "--apply")
    assert not document.parent.exists()
    assert _snapshot(tmp_path / "notebook/studies/copper") == before_move
    assert "studies/copper" in _run(tmp_path)
    assert template.read_bytes() == original
    assert photo.read_bytes() == PNG


class _Page(HTMLParser):
    def __init__(self) -> None:
        super().__init__()
        self.links: list[str] = []
        self.images: list[str] = []
        self.headings: list[str] = []
        self._heading: list[str] | None = None

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        values = dict(attrs)
        if tag == "a" and (href := values.get("href")):
            self.links.append(href)
        if tag == "img" and (src := values.get("src")):
            self.images.append(src)
        if tag in {"h1", "h2", "h3", "h4", "h5", "h6"}:
            self._heading = []

    def handle_data(self, data: str) -> None:
        if self._heading is not None:
            self._heading.append(data)

    def handle_endtag(self, tag: str) -> None:
        if tag in {"h1", "h2", "h3", "h4", "h5", "h6"}:
            if self._heading is not None:
                self.headings.append("".join(self._heading).strip())
            self._heading = None


def parse_html(path: Path) -> _Page:
    page = _Page()
    page.feed(path.read_text(encoding="utf-8"))
    page.close()
    return page


def _targets(page: Path, references: list[str]) -> set[Path]:
    targets: set[Path] = set()
    for reference in references:
        url = urlsplit(reference)
        if url.scheme or url.netloc or not url.path or url.path.startswith("/"):
            continue
        target = (page.parent / unquote(url.path)).resolve()
        if target.is_dir():
            target = target / "index.html"
        targets.add(target)
    return targets


@pytest.mark.slow
def test_quarto_notebook_render(tmp_path: Path) -> None:
    quarto = shutil.which("quarto")
    assert quarto is not None, "Quarto is required for integrated acceptance"
    write_text(
        tmp_path / "_quarto.yml",
        "project:\n  type: website\n  output-dir: docs\n"
        '  render: ["index.qmd", "notebook/**/index.qmd"]\n'
        "website:\n  title: Acceptance\n  site-url: https://example.invalid/\n"
        "format: html\n",
    )
    write_text(
        tmp_path / "index.qmd", "# Acceptance\n\n[Notebook](notebook/index.qmd)\n"
    )
    notebook = tmp_path / "notebook"
    notebook.mkdir(exist_ok=True)
    shutil.copyfile(ROOT / "notebook/index.qmd", notebook / "index.qmd")
    shutil.copyfile(ROOT / "notebook/_template.qmd", notebook / "_template.qmd")
    for kind in ("narrative", "structured", "hybrid"):
        folder = notebook / "notes" / kind
        metadata = f"---\ntitle: Acceptance {kind}\ndate: 2026-12-11\n"
        if kind != "narrative":
            metadata += (
                "categories: [Study]\nstudio-resources:\n"
                "- id: 1\n  type: image\n  filename: photo.png\n"
                "  title: Acceptance photograph\n"
            )
        body = "\n## Acceptance observations\n\nNarrative evidence.\n"
        if kind == "structured":
            body = "\n"
        if kind != "narrative":
            body += "\n{{< include ../../_template.qmd >}}\n"
        write_text(folder / "index.qmd", metadata + "---\n" + body)
        if kind != "narrative":
            (folder / "photo.png").write_bytes(PNG)
    write_text(notebook / "notes/_index.qmd", "---\ntitle: Excluded template\n---\n")
    before = _snapshot(notebook)
    config = (tmp_path / "_quarto.yml").read_bytes()
    home = (tmp_path / "index.qmd").read_bytes()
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
    docs = tmp_path / "docs/notebook"
    listing = parse_html(docs / "index.html")
    assert not (docs / "notes/_index.html").exists()
    assert not (docs / "_template.html").exists()
    assert not any("_index.html" in link for link in listing.links)
    for kind in ("narrative", "structured", "hybrid"):
        folder = docs / "notes" / kind
        page = folder / "index.html"
        html = parse_html(page)
        assert page in _targets(docs / "index.html", listing.links)
        if kind != "structured":
            assert "Acceptance observations" in html.headings
            assert "Narrative evidence." in page.read_text(encoding="utf-8")
        if kind != "narrative":
            assert "Supporting images" in html.headings
            assert folder / "photo.png" in _targets(page, html.images)
            assert (folder / "photo.png").read_bytes() == PNG
    for page in [tmp_path / "docs/index.html", *docs.rglob("index.html")]:
        parsed = parse_html(page)
        for target in _targets(page, parsed.links + parsed.images):
            assert target.is_file(), (page, target)
    for name, content in before.items():
        assert (notebook / name).read_bytes() == content, name
    assert (tmp_path / "_quarto.yml").read_bytes() == config
    assert (tmp_path / "index.qmd").read_bytes() == home
    assert docs / "index.html" in _targets(
        tmp_path / "docs/index.html", parse_html(tmp_path / "docs/index.html").links
    )
