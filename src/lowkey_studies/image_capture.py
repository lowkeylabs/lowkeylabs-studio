"""Conservative filename hints for explicit image-first capture."""

import re
from datetime import date
from pathlib import Path

_DATE = re.compile(r"(?<!\d)(\d{4})([-_]?)(\d{2})\2(\d{2})(?!\d)")


def image_hints(path: Path) -> tuple[str | None, str | None]:
    """Return a descriptive title and a validated ISO date, when available."""
    stem = path.stem
    parsed: str | None = None
    for match in _DATE.finditer(stem):
        try:
            parsed = date(int(match[1]), int(match[3]), int(match[4])).isoformat()
        except ValueError:
            continue
        stem = stem[: match.start()] + " " + stem[match.end() :]
        break
    stem = re.sub(
        r"^(?:IMG|PXL|DSCF|DSC|DCIM|MVIMG)(?=[ _-]|\d|$)[ _-]*",
        "",
        stem,
        flags=re.I,
    )
    stem = re.sub(r"\b\d+\b", " ", re.sub(r"[_-]+", " ", stem))
    title = " ".join(stem.split())
    if not any(char.isalpha() for char in title):
        return None, parsed
    return title[0].upper() + title[1:], parsed
