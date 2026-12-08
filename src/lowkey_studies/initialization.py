"""Initialize missing study documents without modifying existing content."""

import json
import re
from pathlib import Path

from lowkey_studies.discovery import NOTEBOOK_ROOT, discover_uninitialized_studies


def initialize_studies(repository_root: Path) -> tuple[Path, ...]:
    """Create minimal QMD documents in deterministic order."""
    studies = discover_uninitialized_studies(repository_root / NOTEBOOK_ROOT)
    created: list[Path] = []
    for study in studies:
        title = re.sub(r"[-_]+", " ", study.name).strip().title() or study.name
        # A JSON-quoted string is also a valid YAML double-quoted scalar.
        content = f"---\ntitle: {json.dumps(title, ensure_ascii=False)}\n---\n"
        document = study / "index.qmd"
        with document.open("x", encoding="utf-8", newline="\n") as stream:
            stream.write(content)
        created.append(document)
    return tuple(created)
