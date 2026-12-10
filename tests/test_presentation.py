from pathlib import Path

from lowkey_studies.presentation import Section, render_document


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
    sections = [
        Section("projects", "Projects", "project"),
        Section("videos", "Videos", "video"),
    ]
    result = render_document(host, sections)
    assert "## Videos" in result
    assert "## Projects" not in result
    assert host.read_text() == source
    host.write_text(
        source.replace(
            "categories:", "studio-presentation: {mode: diagnostic}\ncategories:"
        )
    )
    result = render_document(host, sections)
    assert result.index("## Projects") < result.index("## Videos")
    assert "available: 0" in result
