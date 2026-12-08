"""In-memory front matter editing contracts."""

import pytest

from lowkey_studies.frontmatter import edit_frontmatter


@pytest.mark.parametrize("newline", [b"\n", b"\r\n"])
def test_edit_preserves_body(newline: bytes) -> None:
    source = newline.join(
        [
            b"\xef\xbb\xbf---",
            b"title: 'Old' # keep",
            b"nested: {a: true}",
            b"---",
            b"",
            b"Body",
            b"",
        ]
    )
    result = edit_frontmatter(source, lambda metadata: metadata.update(title="New"))
    assert b'title: "New" # keep' in result
    assert b"nested: {a: true}" in result
    assert result.startswith(b"\xef\xbb\xbf---" + newline)
    assert result.endswith(newline.join([b"---", b"", b"Body", b""]))


def test_noop() -> None:
    source = b"---\ntitle:   'Old'\n---\nBody"
    assert edit_frontmatter(source, lambda _: None) == source


def test_list_strings() -> None:
    result = edit_frontmatter(
        b"---\ncategories: [UV]\n---\n",
        lambda metadata: metadata.update(categories=["true", "Copper"]),
    )
    assert b'"true"' in result
    assert b'"Copper"' in result


@pytest.mark.parametrize(
    "source",
    [b"Body", b"---\nx: 1", b"---\n- x\n---\n", b"---\nx: 1\nx: 2\n---\n"],
)
def test_invalid(source: bytes) -> None:
    with pytest.raises(ValueError):
        edit_frontmatter(source, lambda _: None)
