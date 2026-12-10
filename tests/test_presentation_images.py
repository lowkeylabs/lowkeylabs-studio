from pathlib import Path

import pytest
from tests_presentation_support import render_template


@pytest.fixture
def host(tmp_path: Path) -> Path:
    (tmp_path / "_quarto.yml").write_text("project: {type: website}\n")
    entry = tmp_path / "notebook" / "entry"
    entry.mkdir(parents=True)
    for name in ("before", "after", "detail"):
        (entry / f"{name}.png").write_bytes(b"fixture")
    path = entry / "index.qmd"
    path.write_text(
        "---\ncategories: [Creation]\nstudio-resources:\n"
        "- {id: 7, type: image, id-name: before, filename: before.png}\n"
        "- {id: 2, type: image, id-name: after, filename: after.png}\n"
        "- {id: 9, type: image, filename: detail.png}\n---\nNarrative\n"
    )
    return path


def test_pair_and_gallery(host: Path) -> None:
    source = host.read_bytes()
    result = render_template(host, gallery_first=True)
    assert result.count('src="before.png"') == 1
    assert result.count('src="after.png"') == 1
    assert result.index('src="before.png"') < result.index('src="after.png"')
    assert result.index('src="detail.png"') < result.index("## Material transformation")
    assert host.read_bytes() == source


def test_ineligible_pair(host: Path) -> None:
    host.write_text(host.read_text().replace("Creation", "Example"))
    result = render_template(host, gallery_first=True)
    assert "## Material transformation" not in result
    assert 'src="before.png"' in result


def test_incomplete_pair(host: Path) -> None:
    (host.parent / "after.png").unlink()
    result = render_template(host, gallery_first=True)
    assert "## Material transformation" not in result
    assert 'src="before.png"' in result


def test_cascade_columns(host: Path) -> None:
    (host.parent.parent / "_metadata.yml").write_text(
        "studio-presentation:\n  sections:\n    supporting-images: {columns: 4}\n"
    )
    assert "repeat(4,minmax" in render_template(host, gallery_first=True)


def test_disabled_pair(host: Path) -> None:
    (host.parent / "_metadata.yml").write_text(
        "studio-presentation:\n  sections:\n"
        "    material-transformation: {enabled: false}\n"
    )
    result = render_template(host, gallery_first=True)
    assert "## Material transformation" not in result
    assert 'src="after.png"' in result


def test_all_and_diagnostic(host: Path) -> None:
    source = host.read_text().replace("Creation", "Example")
    host.write_text(
        source.replace("categories:", "studio-presentation: {mode: all}\ncategories:")
    )
    result = render_template(host)
    assert "## Material transformation" in result
    assert result.count('src="before.png"') == 1
    host.write_text(
        source.replace(
            "categories:", "studio-presentation: {mode: diagnostic}\ncategories:"
        )
    )
    result = render_template(host)
    assert "category eligible: False" in result
    assert "## Project files" in result
    assert "## Video resources" in result
