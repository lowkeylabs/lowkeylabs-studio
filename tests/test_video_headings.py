"""Video resources contribute nested headings to native Quarto navigation."""

from pathlib import Path

from tests_presentation_support import render_template


def test_video_headings(tmp_path: Path) -> None:
    (tmp_path / "_quarto.yml").write_text("project: {type: website}\n")
    host = tmp_path / "notebook/notes/example/index.qmd"
    host.parent.mkdir(parents=True)
    host.write_text(
        "---\nstudio-resources:\n"
        "- {id: 1, type: video, title: First video, "
        "url: 'https://example.com/first', note: 'A & B < C'}\n"
        "- {id: 2, type: video, title: Second video, "
        "url: 'https://example.com/second'}\n"
        "- {id: 3, type: video, title: Third video, "
        "url: 'https://example.com/third', note: '   '}\n---\n"
    )
    result = render_template(host)
    assert result.index("## Video resources") < result.index("### First video")
    assert result.index("### First video") < result.index("### Second video")
    assert "https://example.com/first" in result
    assert "https://example.com/second" in result
    note = "<p>A &amp; B &lt; C</p>"
    assert result.index("### First video") < result.index(note)
    assert result.index(note) < result.index("https://example.com/first")
    assert result.count("<p>") == 1
    assert "### Third video\n\n<a " in result
