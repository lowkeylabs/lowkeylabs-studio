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
        "tools=UV or tools=MOPA",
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
