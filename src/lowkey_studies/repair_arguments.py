"""Parse explicit author-owned metadata assignments."""

import re
from pathlib import Path
from typing import cast

from ruamel.yaml import YAML
from ruamel.yaml.error import YAMLError

from lowkey_studies.metadata_repair import EDITABLE_FIELDS, parse_answer


def assignments(arguments: tuple[str, ...], folder: Path) -> dict[str, object]:
    result: dict[str, object] = {}
    yaml = YAML(typ="safe")
    yaml.allow_duplicate_keys = False
    for argument in arguments:
        key, sep, raw = argument.partition("=")
        if not sep or not re.fullmatch(r"[A-Za-z_][A-Za-z0-9_-]*", key):
            raise ValueError(f"Expected key=value: {argument}")
        if key in result:
            raise ValueError(f"Duplicate assignment: {key}")
        if key in {"resources", "studio-resources"}:
            raise ValueError(f"Protected resource field: {key}")
        if key in EDITABLE_FIELDS and key != "categories":
            result[key] = parse_answer(key, raw, folder)
            continue
        try:
            value: object = yaml.load(raw)  # pyright: ignore[reportUnknownMemberType]
        except YAMLError as exc:
            raise ValueError(f"Invalid YAML value for {key}: {exc}") from exc
        if key == "categories":
            if isinstance(value, list):
                items = cast(list[object], value)
                if not items or not all(
                    isinstance(item, str) and item.strip() for item in items
                ):
                    raise ValueError("Expected nonempty category names")
                result[key] = items
            else:
                result[key] = parse_answer(key, raw, folder)
        else:
            result[key] = value
    return result
