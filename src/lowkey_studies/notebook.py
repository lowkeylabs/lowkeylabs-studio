"""Read-only catalog of Notebook documents."""

from dataclasses import dataclass
from pathlib import Path

from lowkey_studies.discovery import checked_directory
from lowkey_studies.frontmatter import read_frontmatter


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
