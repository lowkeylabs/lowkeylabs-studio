"""Native Quarto lightbox cards and source attribution."""

import shutil
import subprocess
from pathlib import Path

import pytest
from tests_presentation_support import render_template

from lowkey_studies.presentation import gallery, image_card, source_page


def test_lightbox_title_parent_and_notes(tmp_path: Path) -> None:
    (tmp_path / "_quarto.yml").write_text("project: {type: website}\n")
    entry = tmp_path / "notebook" / "examples" / "sample"
    entry.mkdir(parents=True)
    (entry / "sample.png").write_bytes(b"image")
    host = entry / "index.qmd"
    host.write_text(
        "---\ntitle: Sample\ncategories: [Example]\nstudio-resources:\n"
        "- id: 1\n  type: image\n  filename: sample.png\n"
        '  title: "Example & source"\n'
        '  url-parent: "https://www.etsy.com/listing/123?x=1&y=2"\n'
        '  notes: "First line\\nSecond line"\n'
        "---\n{{< include ../../_template.qmd >}}\n"
    )
    before = host.read_bytes()
    out = render_template(host)
    assert ".studio-resource-grid" in out
    assert ".studio-resource-card" in out
    assert '.lightbox group="studio-resources"' in out
    assert "](<sample.png>)" in out
    assert '<a href="https://www.etsy.com/listing/123?x=1&amp;y=2">' in out
    assert "Example &amp; source</a>" in out
    assert "First line" in out and "Second line" in out
    assert host.read_bytes() == before


def test_image_without_parent_keeps_plain_caption_and_legacy_note() -> None:
    rendered = image_card(
        "photo.png", "Detail", 600, {"type": "image", "note": "A note"}
    )
    assert '.lightbox group="studio-resources"' in rendered
    assert '<div class="studio-resource-title">Detail</div>' in rendered
    assert 'class="studio-resource-notes">A note</p>' in rendered
    assert "<a href=" not in rendered


def test_source_page_rejects_unsafe_links() -> None:
    for url in (
        "javascript:alert(1)",
        "data:text/html,hi",
        "https://user:pass@example.com/a",
        "https://example.com/has space",
        "//example.com/item",
    ):
        assert source_page({"url-parent": url}) is None
    assert source_page({"url-parent": "https://example.com/item"}) == (
        "https://example.com/item"
    )


def test_image_text_is_escaped_for_markup() -> None:
    result = image_card(
        "photo.png",
        "Title [A] <script>",
        250,
        {"notes": "<script>bad</script>", "url-parent": "https://example.com"},
    )
    assert "Title \\[A\\] <script>" not in result
    assert "&lt;script&gt;" in result
    assert '<a href="https://example.com">' in result
    assert "<script>bad</script>" not in result


@pytest.mark.skipif(shutil.which("quarto") is None, reason="Quarto not installed")
def test_generated_markdown_is_native_html_with_image() -> None:
    card = image_card(
        "sample.png",
        "Example",
        600,
        {"url-parent": "https://example.com/listing", "notes": "Context"},
    )
    result = subprocess.run(
        ["quarto", "pandoc", "-f", "markdown+fenced_divs", "-t", "html"],
        input=gallery([card], 3),
        capture_output=True,
        text=True,
        check=True,
    )
    assert 'class="studio-resource-grid"' in result.stdout
    assert 'class="studio-resource-card"' in result.stdout
    assert 'class="lightbox"' in result.stdout
    assert 'src="sample.png"' in result.stdout
    assert "<figcaption" not in result.stdout
    assert 'href="https://example.com/listing"' in result.stdout


def test_transformation_cards_include_parent_and_notes(tmp_path: Path) -> None:
    (tmp_path / "_quarto.yml").write_text("project: {type: website}\n")
    entry = tmp_path / "notebook" / "fabrications" / "copper"
    entry.mkdir(parents=True)
    for name in ("before", "after"):
        (entry / f"{name}.png").write_bytes(b"fixture")
    host = entry / "index.qmd"
    host.write_text(
        "---\ncategories: [Creation]\nstudio-resources:\n"
        "- {id: 1, type: image, id-name: before, filename: before.png, "
        "title: Before, notes: Preparation}\n"
        "- {id: 2, type: image, id-name: after, filename: after.png, "
        "title: After, url-parent: 'https://example.com/context'}\n---\n"
    )
    output = render_template(host)
    assert "## Material transformation" in output
    assert "## Supporting images" not in output
    assert output.count('.lightbox group="studio-resources"') == 2
    assert "Preparation" in output
    assert '<a href="https://example.com/context">After</a>' in output


@pytest.mark.parametrize("resource", [{}, {"notes": ""}, {"notes": " \n "}])
def test_card_has_one_title_and_no_empty_notes(resource: dict[str, object]) -> None:
    card = image_card("sample.png", "Detail", 600, resource)
    assert card.count('class="studio-resource-title"') == 1
    assert card.index('class="studio-resource-title"') < card.index("![](")
    assert 'fig-alt="Detail"' in card
    assert "studio-resource-notes" not in card
    assert "studio-resource-caption" not in card


def test_linked_title_precedes_image_and_notes_follow() -> None:
    card = image_card(
        "sample.png",
        "Detail",
        600,
        {"url-parent": "https://example.com/item", "notes": "Context"},
    )
    assert card.index('href="https://example.com/item"') < card.index("![](")
    assert card.index("![](") < card.index('class="studio-resource-notes"')
