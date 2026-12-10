from pathlib import Path

from tests_presentation_support import render_template


def test_cascade_and_visibility(tmp_path: Path) -> None:
    (tmp_path / "_quarto.yml").write_text("project: {type: website}\n")
    notebook = tmp_path / "notebook"
    host = notebook / "examples" / "entry" / "index.qmd"
    host.parent.mkdir(parents=True)
    (notebook / "_metadata.yml").write_text("studio-presentation: {mode: diagnostic}\n")
    (host.parent.parent / "_metadata.yml").write_text(
        "studio-presentation: {mode: normal}\n"
    )
    source = (
        "---\ncategories: [Example]\nstudio-resources:\n"
        "- id: 1\n  type: video\n  url: https://example.com/video\n---\nNarrative\n"
    )
    host.write_text(source)
    result = render_template(host)
    assert "## Video resources" in result
    assert "## Project files" not in result
    assert host.read_text() == source
    host.write_text(
        source.replace(
            "categories:", "studio-presentation: {mode: diagnostic}\ncategories:"
        )
    )
    result = render_template(host)
    assert result.index("## Project files") < result.index("## Video resources")
    assert "available: 0" in result
