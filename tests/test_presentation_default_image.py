"""Verify explicit and suppressed Notebook images in a real Quarto render."""

import os
import shutil
import subprocess
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]


@pytest.mark.slow
@pytest.mark.skipif(shutil.which("quarto") is None, reason="Quarto not installed")
def test_default_image_and_explicit_override(tmp_path: Path) -> None:
    (tmp_path / "_quarto.yml").write_text(
        "project:\n  type: website\n  output-dir: docs\n"
        '  render: ["notebook/**/index.qmd"]\n'
        "website:\n  title: Acceptance\nformat:\n  html:\n    lightbox: true\n"
    )
    for name in (
        "notebook/_metadata.yml",
        "notebook/_template.qmd",
        "templates/title-block.html",
        "assets/studio-confluence.svg",
    ):
        target = tmp_path / name
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(ROOT / name, target)
    for name in ("default", "explicit"):
        folder = tmp_path / "notebook" / name
        folder.mkdir()
        shutil.copyfile(ROOT / "assets/studio-confluence.svg", folder / "photo.svg")
        image = "image: photo.svg\n" if name == "explicit" else "image: false\n"
        (folder / "index.qmd").write_text(
            f"---\ntitle: {name}\n{image}studio-resources:\n"
            "- {id: 1, type: image, filename: photo.svg, title: Detail}\n"
            "---\n\n{{< include ../_template.qmd >}}\n"
        )
    result = subprocess.run(
        ["quarto", "render"],
        cwd=tmp_path,
        env={**os.environ, "QUARTO_PYTHON": sys.executable},
        capture_output=True,
        text=True,
        timeout=300,
        check=False,
    )
    assert result.returncode == 0, result.stdout + result.stderr
    for name in ("default", "explicit"):
        page = (tmp_path / "docs/notebook" / name / "index.html").read_text()
        if name == "default":
            assert 'class="studio-title-image"' not in page
        else:
            title = page.split('class="studio-title-image"', 1)[1].split("</div>", 1)[0]
            assert "photo.svg" in title
            assert "studio-resource-grid" not in title
        assert 'class="lightbox"' in page
        assert "studio-resource-notes" not in page
        assert "<figcaption" not in page
