"""Read-only validation of QMD YAML front matter."""

from pathlib import Path
from typing import cast

from ruamel.yaml import YAML
from ruamel.yaml.error import YAMLError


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
        metadata: object = yaml.load("\n".join(lines[1:end]))  # pyright: ignore[reportUnknownMemberType]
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
