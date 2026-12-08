"""Compile independent, case-insensitive metadata predicates."""

import re
from collections.abc import Mapping
from dataclasses import dataclass
from datetime import date
from typing import cast


class SelectorSyntaxError(ValueError):
    """A malformed selector expression."""


def _scalar(value: object) -> str | None:
    if isinstance(value, (str, bool, int, float, date)):
        return str(value).casefold()
    return None


@dataclass(frozen=True)
class Selector:
    """An immutable compiled metadata predicate."""

    field: str
    operator: str
    values: tuple[str, ...] = ()

    def matches(self, metadata: Mapping[str, object]) -> bool:
        """Evaluate without changing the supplied metadata."""
        keys = [key for key in metadata if key.casefold() == self.field]
        if len(keys) > 1:
            raise ValueError(f"Ambiguous metadata field: {self.field}")
        if self.operator == "exists":
            return bool(keys)
        if self.operator == "absent":
            return not keys
        value = metadata[keys[0]] if keys else None
        items = cast(list[object], value) if isinstance(value, list) else [value]
        actual = {text for item in items if (text := _scalar(item)) is not None}
        expected = set(self.values)
        if self.operator in ("=", "allin"):
            return expected <= actual
        if self.operator == "in":
            return bool(expected & actual)
        if self.operator in ("!=", "notin"):
            return not bool(expected & actual)
        raise ValueError(f"Unknown selector operator: {self.operator}")


class _Parser:
    def __init__(self, expression: str) -> None:
        self.expression = expression
        self.position = 0

    def error(self, message: str) -> SelectorSyntaxError:
        return SelectorSyntaxError(
            f"{message} at column {self.position + 1}\n"
            f"{self.expression}\n{' ' * self.position}^"
        )

    def take(self, literal: str) -> bool:
        if self.expression.startswith(literal, self.position):
            self.position += len(literal)
            return True
        return False

    def pattern(self, pattern: str) -> str | None:
        match = re.match(pattern, self.expression[self.position :])
        if match is None:
            return None
        self.position += len(match[0])
        return match[0]

    def value(self) -> str:
        if self.position == len(self.expression):
            raise self.error("Expected a value")
        quote = self.expression[self.position]
        if quote in ('"', "'"):
            self.position += 1
            chars: list[str] = []
            while self.position < len(self.expression):
                char = self.expression[self.position]
                self.position += 1
                if char == quote:
                    return "".join(chars).casefold()
                if char == "\\":
                    if self.position == len(self.expression):
                        raise self.error("Unterminated escape")
                    char = self.expression[self.position]
                    if char not in (quote, "\\"):
                        raise self.error("Unsupported escape")
                    self.position += 1
                chars.append(char)
            raise self.error("Unterminated quoted value")
        value = self.pattern(r"[^\s,()=!\"'\\]+")
        if value is None:
            raise self.error("Expected a value")
        return value.casefold()

    def values(self) -> tuple[str, ...]:
        values = [self.value()]
        while self.take(","):
            values.append(self.value())
        return tuple(values)

    def predicate(self) -> Selector:
        absent = self.take("!")
        field = self.pattern(r"[^\s,()=!\"'\\]+")
        if field is None:
            raise self.error("Expected a field name")
        field = field.casefold()
        if absent:
            return Selector(field, "absent")
        for operator in ("!=", "="):
            if self.take(operator):
                return Selector(field, operator, self.values())
        keyword = self.pattern(r"(?i)\s+(allin|notin|in)\s+")
        if keyword is not None:
            if not self.take("("):
                raise self.error("Expected opening parenthesis")
            values = self.values()
            if not self.take(")"):
                raise self.error("Expected closing parenthesis")
            return Selector(field, keyword.strip().casefold(), values)
        return Selector(field, "exists")


def compile_selector(expression: str) -> Selector:
    """Compile a single predicate; reject unconsumed input."""
    parser = _Parser(expression)
    selector = parser.predicate()
    if parser.position != len(expression):
        raise parser.error("Unexpected input")
    return selector
