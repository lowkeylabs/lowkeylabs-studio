"""Read and edit QMD YAML front matter in memory."""

from collections.abc import Callable
from copy import deepcopy
from io import StringIO
from pathlib import Path
from typing import cast

from ruamel.yaml import YAML
from ruamel.yaml.error import YAMLError
from ruamel.yaml.scalarstring import DoubleQuotedScalarString


def read_frontmatter(path: Path) -> dict[str, object]:
    """Read optional leading YAML metadata without modifying the document."""
    lines = path.read_text(encoding="utf-8-sig").splitlines()
    if not lines or lines[0].rstrip() != "---":
        return {}
    for end in range(1, len(lines)):
        if lines[end].rstrip() == "---":
            break
    else:
        raise ValueError(f"Unterminated front matter: {path}")
    yaml = YAML(typ="safe")
    yaml.allow_duplicate_keys = False
    try:
        metadata: object = yaml.load(  # pyright: ignore[reportUnknownMemberType]
            "\n".join(lines[1:end])
        )
    except YAMLError as exc:
        raise ValueError(f"Invalid YAML front matter in {path}: {exc}") from exc
    if metadata is None:
        return {}
    if not isinstance(metadata, dict):
        raise ValueError(f"Front matter must be a mapping: {path}")
    mapping = cast(dict[object, object], metadata)
    result: dict[str, object] = {}
    for key, value in mapping.items():
        if not isinstance(key, str):
            raise ValueError(f"Front matter keys must be strings: {path}")
        result[key] = value
    return result


def _ordered_value(value: object) -> object:
    """Represent YAML collections with mapping order retained."""
    if isinstance(value, dict):
        mapping = cast(dict[object, object], value)
        return (
            "mapping",
            tuple((key, _ordered_value(item)) for key, item in mapping.items()),
        )
    if isinstance(value, list):
        return (
            "sequence",
            tuple(_ordered_value(item) for item in cast(list[object], value)),
        )
    return ("scalar", type(value), value)


def edit_frontmatter(
    source: bytes,
    edit: Callable[[dict[str, object]], None],
) -> bytes:
    """Edit existing metadata in memory, retaining the original document body."""
    lines = source.splitlines(keepends=True)
    if not lines or lines[0].decode("utf-8-sig").rstrip() != "---":
        raise ValueError("Document requires YAML front matter")
    for end in range(1, len(lines)):
        if lines[end].rstrip() == b"---":
            break
    else:
        raise ValueError("Unterminated front matter")

    yaml = YAML()
    yaml.preserve_quotes = True
    yaml.allow_duplicate_keys = False
    yaml.indent(mapping=2, sequence=4, offset=2)
    yaml.width = 88

    try:
        loaded: object = yaml.load(  # pyright: ignore[reportUnknownMemberType]
            b"".join(lines[1:end]).decode("utf-8")
        )
    except YAMLError as exc:
        raise ValueError(f"Invalid YAML front matter: {exc}") from exc
    if not isinstance(loaded, dict) or not all(
        isinstance(key, str) for key in cast(dict[object, object], loaded)
    ):
        raise ValueError("Front matter requires a mapping with string keys")

    metadata = cast(dict[str, object], loaded)
    before = deepcopy(metadata)
    edit(metadata)

    if _ordered_value(metadata) == _ordered_value(before):
        return source

    for key, value in metadata.items():
        if key in before and value == before[key]:
            continue
        if isinstance(value, str):
            metadata[key] = DoubleQuotedScalarString(value)
        elif isinstance(value, list):
            items = cast(list[object], value)
            for index, item in enumerate(items):
                if type(item) is str:
                    items[index] = DoubleQuotedScalarString(item)

    output = StringIO()
    yaml.dump(metadata, output)  # pyright: ignore[reportUnknownMemberType]
    header = output.getvalue().encode("utf-8")

    if lines[0].endswith(b"\r\n"):
        header = header.replace(b"\n", b"\r\n")

    return lines[0] + header + b"".join(lines[end:])
