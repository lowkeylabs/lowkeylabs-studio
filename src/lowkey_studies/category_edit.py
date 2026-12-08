"""Explicit, in-memory category transformations."""

from typing import cast

from ruamel.yaml.scalarstring import DoubleQuotedScalarString

from lowkey_studies.frontmatter import edit_frontmatter


def edit_categories(
    source: bytes, sources: tuple[str, ...], target: str | None
) -> bytes:
    """Replace matching categories with target, or remove them if target is None."""
    if not sources or any(not name.strip() for name in sources):
        raise ValueError("At least one nonblank source category is required")
    if target is not None and not target.strip():
        raise ValueError("Target category must not be blank")
    matches = {name.casefold() for name in sources}
    target_key = target.casefold() if target is not None else None
    lines = source.splitlines()
    if not lines or lines[0].decode("utf-8-sig").rstrip() != "---":
        return source

    def transform(metadata: dict[str, object]) -> None:
        keys = [key for key in metadata if key.casefold() == "categories"]
        if len(keys) > 1:
            raise ValueError("Ambiguous categories field")
        if not keys:
            return
        key = keys[0]
        value = metadata[key]
        if isinstance(value, str):
            if value.casefold() in matches:
                metadata[key] = target if target is not None else []
            return
        if not isinstance(value, list):
            return
        items = cast(list[object], value)
        if not any(isinstance(i, str) and i.casefold() in matches for i in items):
            return
        # Edit in place to retain sequence style and surviving item comments.
        emitted = False
        index = 0
        while index < len(items):
            item = items[index]
            if isinstance(item, str) and (
                item.casefold() in matches or item.casefold() == target_key
            ):
                if target is None or emitted:
                    del items[index]
                    continue
                items[index] = DoubleQuotedScalarString(target)
                emitted = True
            index += 1

    return edit_frontmatter(source, transform)
