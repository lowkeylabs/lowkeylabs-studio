"""Parse explicit author-owned metadata assignments."""

import re
from pathlib import Path
from typing import cast

from ruamel.yaml import YAML
from ruamel.yaml.error import YAMLError

from lowkey_studies.frontmatter import read_frontmatter
from lowkey_studies.metadata_repair import EDITABLE_FIELDS, parse_answer


def _category_names(value: object) -> list[str]:
    if isinstance(value, str) and value.strip():
        return [value]
    if isinstance(value, list):
        items = cast(list[object], value)
        if all(isinstance(item, str) and item.strip() for item in items):
            return cast(list[str], items)
    raise ValueError("Expected nonempty category names")


def assignments(arguments: tuple[str, ...], folder: Path) -> dict[str, object]:
    result: dict[str, object] = {}
    seen: set[str] = set()
    yaml = YAML(typ="safe")
    yaml.allow_duplicate_keys = False
    for argument in arguments:
        key, sep, raw = argument.partition("=")
        operator = "="
        if key in {"categories+", "categories-"}:
            operator = key[-1] + "="
            key = "categories"
        if not sep or not re.fullmatch(r"[A-Za-z_][A-Za-z0-9_-]*", key):
            raise ValueError(f"Expected key=value: {argument}")
        if key in seen:
            raise ValueError(f"Duplicate assignment: {key}")
        seen.add(key)
        if key in {"resources", "studio-resources"}:
            raise ValueError(f"Protected resource field: {key}")
        if key == "image-default":
            if raw.casefold() != "false" or "image" in seen:
                raise ValueError("Expected image-default=false without image")
            seen.add("image")
            current = read_frontmatter(folder / "index.qmd")
            if "image" not in current:
                result["image"] = False
            continue
        if key in EDITABLE_FIELDS and key != "categories":
            result[key] = parse_answer(key, raw, folder)
            continue
        try:
            value: object = yaml.load(raw)  # pyright: ignore[reportUnknownMemberType]
        except YAMLError as exc:
            raise ValueError(f"Invalid YAML value for {key}: {exc}") from exc
        if key == "categories":
            if isinstance(value, list):
                names = _category_names(cast(list[object], value))
                if not names:
                    raise ValueError("Expected nonempty category names")
            else:
                names = _category_names(parse_answer(key, raw, folder))
            if operator == "=":
                result[key] = names
                continue
            current = read_frontmatter(folder / "index.qmd").get(key)
            existing = [] if current is None else _category_names(current)
            updated = list(existing)
            if operator == "+=":
                known = {name.casefold() for name in existing}
                for name in names:
                    if name.casefold() not in known:
                        updated.append(name)
                        known.add(name.casefold())
            else:
                removed = {name.casefold() for name in names}
                updated = [name for name in existing if name.casefold() not in removed]
            if updated != existing:
                result[key] = updated
        else:
            result[key] = value
    return result
