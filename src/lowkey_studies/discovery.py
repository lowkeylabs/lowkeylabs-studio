"""Read-only discovery of grouped Notebook entries and native XS files."""

from pathlib import Path

NOTEBOOK_GROUPS = ("notes", "equipment", "examples", "fabrications", "studies")
NOTEBOOK_ROOT = "notebook"
DEFAULT_GROUP = "notes"


def _checked_path(path: Path) -> Path:
    """Reject symlink components before resolving a selected path."""
    absolute = path.absolute()
    for component in (*reversed(absolute.parents), absolute):
        if component.is_symlink():
            raise ValueError(f"Symbolic link is not supported: {component}")
    return absolute.resolve(strict=True)


def checked_directory(path: Path) -> Path:
    resolved = _checked_path(path)
    if not resolved.is_dir():
        raise NotADirectoryError(resolved)
    return resolved


def _xs_files(directory: Path) -> tuple[Path, ...]:
    return tuple(
        sorted(
            path
            for path in directory.iterdir()
            if path.suffix.lower() == ".xs" and not path.is_symlink() and path.is_file()
        )
    )


def discover_studies(studies_root: Path) -> tuple[Path, ...]:
    """Return entry directories exactly two levels below the Notebook root."""
    root = checked_directory(studies_root)
    entries: list[Path] = []
    for name in NOTEBOOK_GROUPS:
        group = root / name
        if group.is_symlink():
            raise ValueError(f"Symbolic link is not supported: {group}")
        if not group.exists():
            continue
        entries.extend(
            path
            for path in checked_directory(group).iterdir()
            if not path.is_symlink() and path.is_dir()
        )
    return tuple(sorted(entries))


def discover_intake_projects(
    repository_root: Path, source: Path | None = None
) -> tuple[Path, ...]:
    """Discover a selected XS file or directory; default intake is optional.

    Relative explicit sources are interpreted relative to repository_root.
    No other workspace is searched. Missing explicit sources raise an error.
    """
    root = checked_directory(repository_root)
    selected = root / "local-projects" if source is None else root / source
    try:
        selected = _checked_path(selected)
    except FileNotFoundError:
        if source is None:
            return ()
        raise
    if selected.is_dir():
        return _xs_files(selected)
    if selected.is_file() and selected.suffix.lower() == ".xs":
        return (selected,)
    raise ValueError(f"Expected an XS file or directory: {selected}")


def discover_study_projects(study: Path) -> tuple[Path, ...]:
    """Return immediate regular XS files in a study, without parsing them."""
    return _xs_files(checked_directory(study))


def discover_uninitialized_studies(studies_root: Path) -> tuple[Path, ...]:
    """Return studies missing index.qmd; reject invalid existing entries."""
    missing: list[Path] = []
    for study in discover_studies(studies_root):
        document = study / "index.qmd"
        if document.is_symlink():
            raise ValueError(f"Symbolic link is not supported: {document}")
        if not document.exists():
            missing.append(study)
        elif not document.is_file():
            raise ValueError(f"Expected a regular QMD file: {document}")
    return tuple(missing)
