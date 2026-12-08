"""Read-only category change plans and conservative reference hints."""

from dataclasses import dataclass
from pathlib import Path

from lowkey_studies.category_edit import edit_categories
from lowkey_studies.discovery import NOTEBOOK_ROOT, checked_directory
from lowkey_studies.notebook import list_entries


@dataclass(frozen=True)
class CategoryChange:
    """Repository-relative document and exact before/after bytes."""

    path: Path
    before: bytes
    after: bytes


@dataclass(frozen=True)
class CategoryReference:
    """Potential reference requiring human review, not a parsed selector."""

    path: Path
    line: int
    text: str


@dataclass(frozen=True)
class CategoryPreview:
    changes: tuple[CategoryChange, ...]
    references: tuple[CategoryReference, ...]


def preview_categories(
    repository_root: Path, sources: tuple[str, ...], target: str | None
) -> CategoryPreview:
    """Plan changes and report potential references without writing files."""
    edit_categories(b"", sources, target)  # Validate even for an empty Notebook.
    root = checked_directory(repository_root)
    notebook = root / NOTEBOOK_ROOT
    changes: list[CategoryChange] = []
    for entry in list_entries(notebook):
        path = notebook / entry.path / "index.qmd"
        before = path.read_bytes()
        after = edit_categories(before, sources, target)
        if before != after:
            changes.append(CategoryChange(path.relative_to(root), before, after))

    terms = tuple(name.casefold() for name in sources)
    references: list[CategoryReference] = []
    # Scan authored text only, not generated output or private intake.
    for directory, subdirs, files in root.walk(follow_symlinks=False):
        subdirs[:] = sorted(
            name
            for name in subdirs
            if not name.startswith(".")
            and name not in {"docs", "local-projects", "tests", "src", "assets"}
            and not (directory / name).is_symlink()
        )
        for name in sorted(files):
            path = directory / name
            if path.is_symlink() or not path.is_file():
                continue
            if path.suffix not in {".qmd", ".yml", ".yaml", ".ejs"}:
                continue
            for number, line in enumerate(
                path.read_text(encoding="utf-8-sig").splitlines(), 1
            ):
                if any(term in line.casefold() for term in terms):
                    references.append(
                        CategoryReference(path.relative_to(root), number, line)
                    )
    return CategoryPreview(tuple(changes), tuple(references))
