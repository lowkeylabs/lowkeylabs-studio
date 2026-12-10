from pathlib import Path

import pytest

from lowkey_studies.presentation import Section, render_document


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


def layout() -> list[Section]:
    return [
        Section("images", "Images", "image"),
        Section("pair", "Transformation", "transformation", ("Creation",)),
    ]


def test_pair_and_gallery(host: Path) -> None:
    source = host.read_bytes()
    result = render_document(host, layout())
    assert result.count('src="before.png"') == 1
    assert result.count('src="after.png"') == 1
    assert result.index('src="before.png"') < result.index('src="after.png"')
    assert result.index('src="detail.png"') < result.index("## Transformation")
    assert host.read_bytes() == source


def test_ineligible_pair(host: Path) -> None:
    host.write_text(host.read_text().replace("Creation", "Example"))
    result = render_document(host, layout())
    assert "## Transformation" not in result
    assert 'src="before.png"' in result


def test_incomplete_pair(host: Path) -> None:
    (host.parent / "after.png").unlink()
    result = render_document(host, layout())
    assert "## Transformation" not in result
    assert 'src="before.png"' in result


def test_cascade_columns(host: Path) -> None:
    (host.parent.parent / "_metadata.yml").write_text(
        "studio-presentation:\n  sections:\n    images: {columns: 3}\n"
    )
    assert "repeat(3,minmax" in render_document(host, layout())


def test_disabled_pair(host: Path) -> None:
    (host.parent / "_metadata.yml").write_text(
        "studio-presentation:\n  sections:\n    pair: {enabled: false}\n"
    )
    result = render_document(host, layout())
    assert "## Transformation" not in result
    assert 'src="after.png"' in result
