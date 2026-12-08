"""Collect note metadata before creating any files."""

import csv
from collections.abc import Callable
from datetime import datetime
from io import StringIO
from pathlib import Path
from typing import cast

from ruamel.yaml import YAML
from ruamel.yaml.scalarstring import DoubleQuotedScalarString

from lowkey_studies.categories import list_categories
from lowkey_studies.creation import create_note


def prompt_note(
    notebook_root: Path,
    name: str | None = None,
    *,
    now: datetime | None = None,
    ask: Callable[[str], str] = input,
    show: Callable[[str], None] = print,
) -> Path:
    """Resolve top-level prompt markers in template order before writing."""

    def populate(source: bytes) -> bytes:
        lines = source.splitlines(keepends=True)
        end = next(i for i in range(1, len(lines)) if lines[i].rstrip() == b"---")
        yaml = YAML()
        yaml.preserve_quotes = True
        loaded: object = yaml.load(b"".join(lines[1:end]).decode("utf-8"))  # pyright: ignore[reportUnknownMemberType]
        metadata = cast(dict[str, object], loaded)
        for key, value in metadata.items():
            label = key.replace("-", " ").replace("_", " ").capitalize()
            if value == "prompt":
                default = name if key == "title" else None
                suffix = f" [{default}]" if default else ""
                answer = ask(f"{label}{suffix}: ").strip() or default
                if key == "title" and not answer:
                    raise ValueError("Title is required")
                metadata[key] = DoubleQuotedScalarString(answer) if answer else None
            elif value == ["prompt"]:
                categories = (
                    list_categories(notebook_root) if key == "categories" else ()
                )
                for number, category in enumerate(categories, 1):
                    show(f"{number:3}  {category.name} ({category.count})")
                answer = ask(f"{label} (comma-separated names or category IDs): ")
                items = next(csv.reader([answer], skipinitialspace=True, strict=True))
                selected: dict[str, str] = {}
                known = {
                    category.name.casefold(): category.name for category in categories
                }
                for item in items:
                    item = item.strip()
                    if not item:
                        continue
                    if key == "categories" and item.isdecimal():
                        number = int(item)
                        if not 1 <= number <= len(categories):
                            raise ValueError(f"Unknown category ID: {item}")
                        item = categories[number - 1].name
                    selected.setdefault(
                        item.casefold(), known.get(item.casefold(), item)
                    )
                metadata[key] = [
                    DoubleQuotedScalarString(item) for item in selected.values()
                ]
        title = metadata.get("title")
        if not isinstance(title, str) or not title.strip():
            raise ValueError("Title is required")
        output = StringIO()
        yaml.dump(metadata, output)  # pyright: ignore[reportUnknownMemberType]
        header = output.getvalue().encode("utf-8")
        if lines[0].endswith(b"\r\n"):
            header = header.replace(b"\n", b"\r\n")
        return lines[0] + header + b"".join(lines[end:])

    return create_note(notebook_root, name, now=now, populate=populate)
