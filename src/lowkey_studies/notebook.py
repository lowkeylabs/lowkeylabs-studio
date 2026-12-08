"""Read-only catalog of Notebook documents."""

from dataclasses import dataclass
from pathlib import Path

from lowkey_studies.discovery import checked_directory
from lowkey_studies.frontmatter import read_frontmatter
from lowkey_studies.selectors import compile_selector


@dataclass(frozen=True)
class NotebookEntry:
    """An entry's relative directory and locally authored metadata."""

    path: Path
    metadata: dict[str, object]

    @property
    def title(self) -> str:
        title = self.metadata.get("title")
        return title if isinstance(title, str) and title.strip() else self.path.name


def list_entries(notebook_root: Path) -> tuple[NotebookEntry, ...]:
    """List regular index.qmd files below the root, without following links."""
    root = checked_directory(notebook_root)
    entries: list[NotebookEntry] = []
    for directory, subdirs, files in root.walk(follow_symlinks=False):
        subdirs[:] = [name for name in subdirs if not (directory / name).is_symlink()]
        document = directory / "index.qmd"
        if (
            directory != root
            and "index.qmd" in files
            and not document.is_symlink()
            and document.is_file()
        ):
            entries.append(
                NotebookEntry(directory.relative_to(root), read_frontmatter(document))
            )
    return tuple(sorted(entries, key=lambda entry: entry.path.as_posix()))


def query_entries(notebook_root: Path, *expressions: str) -> tuple[NotebookEntry, ...]:
    """Discover entries matching every expression, without modifying metadata."""
    selectors = tuple(compile_selector(expression) for expression in expressions)
    entries = list_entries(notebook_root)
    if not selectors:
        return entries
    matches: list[NotebookEntry] = []
    for entry in entries:
        metadata = {
            key: value
            for key, value in entry.metadata.items()
            if key.casefold() != "group"
        }
        metadata["group"] = entry.path.parts[0]
        if all(selector.matches(metadata) for selector in selectors):
            matches.append(entry)
    return tuple(matches)


def select_entry(notebook_root: Path, selection: Path) -> NotebookEntry:
    """Select one exact Notebook-relative entry directory without writing."""
    if selection.is_absolute() or not selection.parts or ".." in selection.parts:
        raise ValueError(f"Expected a Notebook-relative entry path: {selection}")
    root = checked_directory(notebook_root)
    folder = checked_directory(root / selection)
    if folder == root or not folder.is_relative_to(root):
        raise ValueError(f"Outside Notebook entries: {selection}")
    document = folder / "index.qmd"
    if document.is_symlink() or not document.is_file():
        raise ValueError(f"Expected a regular Notebook document: {document}")
    return NotebookEntry(folder.relative_to(root), read_frontmatter(document))
