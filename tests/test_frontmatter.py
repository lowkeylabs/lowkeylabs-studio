"""Read-only QMD front-matter validation contracts."""

from pathlib import Path

import pytest

from lowkey_studies.frontmatter import read_frontmatter


@pytest.mark.parametrize("newline", ["\n", "\r\n"])
def test_valid_mapping_preserves_source(tmp_path: Path, newline: str) -> None:
    path = tmp_path / "index.qmd"
    source = newline.join(
        ["---", "title: Sample", "custom: [one, two]", "---", "Body", "---", ""]
    ).encode()
    path.write_bytes(source)
    result = read_frontmatter(path)
    assert result == {"title": "Sample", "custom": ["one", "two"]}
    assert path.read_bytes() == source


@pytest.mark.parametrize("source", ["", "# A note\n", "---\n---\nBody\n"])
def test_absent_or_empty_metadata(tmp_path: Path, source: str) -> None:
    path = tmp_path / "index.qmd"
    path.write_text(source, encoding="utf-8")
    assert read_frontmatter(path) == {}


@pytest.mark.parametrize(
    "header",
    [
        "title: First\ntitle: Second\n",
        "fabrication:\n  equipment: M2\n  equipment: X1\n",
        "title: [unclosed\n",
        "- first\n- second\n",
        "scalar\n",
        "1: value\n",
    ],
)
def test_invalid_metadata(tmp_path: Path, header: str) -> None:
    path = tmp_path / "index.qmd"
    source = f"---\n{header}---\nBody\n".encode()
    path.write_bytes(source)
    with pytest.raises(ValueError):
        read_frontmatter(path)
    assert path.read_bytes() == source


def test_unterminated_header(tmp_path: Path) -> None:
    path = tmp_path / "index.qmd"
    path.write_text("---\ntitle: Sample\n", encoding="utf-8")
    with pytest.raises(ValueError):
        read_frontmatter(path)


def test_missing_document(tmp_path: Path) -> None:
    with pytest.raises(FileNotFoundError):
        read_frontmatter(tmp_path / "index.qmd")


def test_body_is_not_parsed_as_metadata(tmp_path: Path) -> None:
    path = tmp_path / "index.qmd"
    path.write_text("# Note\n\n---\na: 1\na: 2\n---\n", encoding="utf-8")
    assert read_frontmatter(path) == {}
