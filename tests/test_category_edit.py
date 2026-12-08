"""In-memory category maintenance contracts."""

import pytest

from lowkey_studies.category_edit import edit_categories


@pytest.mark.parametrize(
    ("sources", "target", "expected"),
    [
        (("uv",), "UV Laser", b'categories: ["UV Laser", "Copper"]'),
        (("UV", "Copper"), "Metal", b'categories: ["Metal"]'),
        (("UV",), None, b'categories: ["Copper"]'),
        (("UV",), "uv", b'categories: ["uv", "Copper"]'),
    ],
)
def test_transform(
    sources: tuple[str, ...], target: str | None, expected: bytes
) -> None:
    source = b"---\ntitle: Study\ncategories: [UV, Copper]\n---\nBody\r\n"
    result = edit_categories(source, sources, target)
    assert expected in result
    assert result.endswith(b"---\nBody\r\n")
    assert b"title: Study" in result
    assert edit_categories(result, sources, target) == result


def test_merge_existing_target() -> None:
    source = b'---\ncategories: [UV, "UV Laser", "Copper", uv]\n---\n'
    result = edit_categories(source, ("UV",), "UV Laser")
    assert b'categories: ["UV Laser", "Copper"]' in result


@pytest.mark.parametrize(
    "source",
    [b"Body", b"---\ntitle: Study\n---\n", b"---\ncategories: [Copper]\n---\n"],
)
def test_no_match(source: bytes) -> None:
    assert edit_categories(source, ("UV",), "Laser") == source


def test_scalar() -> None:
    assert b'Categories: "Laser"' in edit_categories(
        b"---\nCategories: UV\n---\n", ("UV",), "Laser"
    )


def test_ambiguous() -> None:
    with pytest.raises(ValueError, match="Ambiguous"):
        edit_categories(b"---\nCategories: UV\ncategories: UV\n---\n", ("UV",), None)


@pytest.mark.parametrize(
    ("sources", "target"), [((), None), ((" ",), None), (("UV",), " ")]
)
def test_invalid(sources: tuple[str, ...], target: str | None) -> None:
    with pytest.raises(ValueError):
        edit_categories(b"---\ncategories: UV\n---\n", sources, target)
