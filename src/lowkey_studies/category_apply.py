"""Explicit application of a previously calculated category plan."""

from pathlib import Path
from stat import S_IMODE
from tempfile import NamedTemporaryFile

from lowkey_studies.category_preview import CategoryPreview
from lowkey_studies.discovery import NOTEBOOK_ROOT, checked_directory


def apply_categories(repository_root: Path, plan: CategoryPreview) -> int:
    """Preflight all changes, then write only the planned documents."""
    root = checked_directory(repository_root)
    notebook = checked_directory(root / NOTEBOOK_ROOT)
    pending: list[tuple[Path, bytes, bytes]] = []
    for change in plan.changes:
        path = root / change.path
        parent = checked_directory(path.parent)
        if not parent.is_relative_to(notebook) or parent == notebook:
            raise ValueError(f"Outside Notebook entries: {path}")
        if path.name != "index.qmd" or path.is_symlink() or not path.is_file():
            raise ValueError(f"Invalid Notebook document: {path}")
        if path.read_bytes() != change.before:
            raise ValueError(f"Document changed since preview: {path}")
        pending.append((path, change.before, change.after))
    for path, before, after in pending:
        if path.is_symlink() or path.read_bytes() != before:
            raise ValueError(f"Document changed since preview: {path}")
        _replace_document(path, before, after)
    return len(pending)


def _replace_document(path: Path, before: bytes, after: bytes) -> None:
    """Stage complete bytes beside the original before atomic replacement."""
    mode = S_IMODE(path.stat().st_mode)
    temporary: Path | None = None
    try:
        with NamedTemporaryFile(dir=path.parent, prefix=".lks-", delete=False) as file:
            temporary = Path(file.name)
            file.write(after)
        temporary.chmod(mode)
        checked_directory(path.parent)
        if path.is_symlink() or not path.is_file() or path.read_bytes() != before:
            raise ValueError(f"Document changed since preview: {path}")
        temporary.replace(path)
    finally:
        if temporary is not None:
            temporary.unlink(missing_ok=True)
