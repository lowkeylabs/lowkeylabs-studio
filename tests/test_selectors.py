"""Contracts for independent metadata selectors."""

from datetime import date

import pytest

from lowkey_studies.selectors import SelectorSyntaxError, compile_selector


@pytest.mark.parametrize(
    "expression",
    [
        "categories=uv,COPPER",
        "Categories ALLIN (UV,Copper)",
        "categories in (MOPA,UV)",
        "categories!=MOPA",
        "categories notin (MOPA,CO2)",
        "categories",
        "!missing",
        'author="john leonard"',
        'label="Research, Development"',
        "draft=true",
        "count=42",
        "date=2026-12-08",
        "unicode=STRASSE",
        "categories=UV,UV",
    ],
)
def test_matches(expression: str) -> None:
    metadata: dict[str, object] = {
        "categories": ["UV", "Copper"],
        "author": "John Leonard",
        "label": "Research, Development",
        "draft": True,
        "count": 42,
        "date": date(2026, 12, 8),
        "unicode": "Straße",
    }
    assert compile_selector(expression).matches(metadata)


@pytest.mark.parametrize(
    "expression",
    ["categories=U", "categories=UV,MOPA", "categories!=UV", "!categories"],
)
def test_nonmatches(expression: str) -> None:
    assert not compile_selector(expression).matches({"categories": ["UV"]})


@pytest.mark.parametrize("value", [None, [], {}, [None, {}]])
def test_empty_values(value: object) -> None:
    metadata = {"categories": value}
    assert compile_selector("categories").matches(metadata)
    assert not compile_selector("categories=UV").matches(metadata)
    assert compile_selector("categories!=UV").matches(metadata)


def test_missing() -> None:
    assert compile_selector("!categories").matches({})
    assert compile_selector("categories notin (UV,MOPA)").matches({})
    assert not compile_selector("categories=UV").matches({})


def test_ambiguous_key() -> None:
    with pytest.raises(ValueError, match="Ambiguous"):
        compile_selector("author=x").matches({"Author": "x", "author": "y"})


@pytest.mark.parametrize(
    "expression",
    [
        "",
        "tools=",
        "tools=UV, MOPA",
        "tools=UV ,MOPA",
        "tools=UV Laser",
        "author=John Leonard",
        "tools in (UV, MOPA)",
        "tools=UV,,MOPA",
        "tools=UV,",
        'tools="UV Laser',
        "tools in ()",
        "tools in (UV",
        "tools in ( UV)",
        "tools in (UV )",
        "tools =UV",
        "tools= UV",
        "tools !=UV",
        "!tools=UV",
        "tools==UV",
    ],
)
def test_invalid(expression: str) -> None:
    with pytest.raises(SelectorSyntaxError):
        compile_selector(expression)


def test_quoted_literals() -> None:
    assert compile_selector('tools="UV Laser",MOPA').matches(
        {"tools": ["UV Laser", "MOPA"]}
    )
    assert compile_selector("tools in ('and','a(b)')").matches({"tools": "a(b)"})
    assert compile_selector(r'author="A\"B"').matches({"author": 'A"B'})


@pytest.mark.parametrize(
    ("expression", "expected"),
    [
        ("a or b and c", True),
        ("(a or b) and c", False),
        ("not a and b", False),
        ("not (a and b)", True),
        ("not not a", True),
        ("a AND NOT b", True),
        ("((a))", True),
        ("a or b or c", True),
        ("a and a and !b", True),
        ("tools in (UV,MOPA) and a", True),
        ("tools=UV,MOPA or b", False),
        ('label="a and b" and a', True),
        ("( a )", True),
        ("a or (b and (c or a))", True),
        ("tools=or", False),
        ("not tools!=UV", True),
    ],
)
def test_boolean(expression: str, expected: bool) -> None:
    metadata: dict[str, object] = {
        "a": True,
        "tools": ["UV"],
        "label": "a and b",
    }
    assert compile_selector(expression).matches(metadata) is expected


@pytest.mark.parametrize(
    "expression",
    [
        "a and",
        "a or ",
        "not",
        "not ",
        "a and or b",
        "(a",
        "a)",
        "()",
        "a and(b)",
        "(a)or b",
        "a or tools=UV, MOPA",
        "a or tools in (UV, MOPA)",
        " a",
        "a ",
        "a or b garbage",
    ],
)
def test_invalid_boolean(expression: str) -> None:
    with pytest.raises(SelectorSyntaxError, match="column"):
        compile_selector(expression)


def test_short_circuit() -> None:
    metadata = {"a": True, "B": "x", "b": "y"}
    assert compile_selector("a or b").matches(metadata)
    assert not compile_selector("!a and b").matches(metadata)
    with pytest.raises(ValueError, match="Ambiguous"):
        compile_selector("a and b").matches(metadata)


@pytest.mark.parametrize(
    ("expression", "expected"),
    [
        ("title contains (air,brush)", True),
        ("title CONTAINSALL (AIR,brush)", True),
        ("title contains (air,wood)", True),
        ("title containsall (air,wood)", False),
        ("title notcontains (wood,metal)", True),
        ("title notcontains (air,wood)", False),
        ("title=air", False),
        ('title contains ("brush station")', True),
        ("title contains ('air','brush') and not missing", True),
        ("title contains (wood) or title contains (air)", True),
        ("unicode contains (STRASSE)", True),
        ("categories containsall (digital,laser)", True),
        ("categories contains (42)", False),
        ("count contains (42)", False),
        ("missing notcontains (air)", True),
        ("missing contains (air)", False),
        ("title contains (air,air)", True),
    ],
)
def test_substring(expression: str, expected: bool) -> None:
    metadata: dict[str, object] = {
        "title": "Airbrush Station",
        "unicode": "Straße",
        "categories": ["Digital Fabrication", "UV Laser", 42, None],
        "count": 42,
    }
    assert compile_selector(expression).matches(metadata) is expected


@pytest.mark.parametrize(
    "value", [None, [], {}, [None, {}], True, 42, date(2026, 1, 1)]
)
def test_substring_nontext(value: object) -> None:
    metadata = {"title": value}
    assert not compile_selector("title contains (a)").matches(metadata)
    assert not compile_selector("title containsall (a)").matches(metadata)
    assert compile_selector("title notcontains (a)").matches(metadata)


@pytest.mark.parametrize(
    "expression",
    [
        'title contains ("")',
        "title containsall (air,'')",
        'title notcontains ("")',
        "title contains (air, brush)",
        "title contains (air ,brush)",
        "title contains ( air)",
        "title contains (air )",
        "title contains ()",
        "title contains (air,)",
        "title contains(air)",
        "title contains (air",
        'title or title contains ("")',
    ],
)
def test_invalid_substring(expression: str) -> None:
    with pytest.raises(SelectorSyntaxError, match="column"):
        compile_selector(expression)
