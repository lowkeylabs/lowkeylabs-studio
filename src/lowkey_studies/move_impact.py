"""Conservative, read-only hints about Notebook relocation impacts."""

import posixpath
import re
from dataclasses import dataclass
from pathlib import Path
from typing import Literal
from urllib.parse import quote, unquote, urlsplit

from lowkey_studies.discovery import NOTEBOOK_ROOT, checked_directory
from lowkey_studies.move_plan import MovePlan
from lowkey_studies.notebook import select_entry

_LINK = re.compile(r"\]\(\s*(?:<([^>]+)>|([^\s)]+))|\{\{<\s*include\s+([^\s]+)")
_EXCLUDED = {"docs", "local-projects", "tests", "src", "assets"}


@dataclass(frozen=True)
class UrlChange:
    before: str
    after: str


@dataclass(frozen=True)
class ReferenceHint:
    path: Path
    line: int
    target: str
    kind: Literal["incoming", "outgoing"]


@dataclass(frozen=True)
class MoveImpact:
    urls: tuple[UrlChange, ...]
    references: tuple[ReferenceHint, ...]
    metadata_before: tuple[Path, ...]
    metadata_after: tuple[Path, ...]


def _metadata(root: Path, folder: Path) -> tuple[Path, ...]:
    return tuple(
        candidate.relative_to(root)
        for parent in reversed(folder.parents)
        if parent.is_relative_to(root)
        for candidate in (parent / "_metadata.yml", parent / "_metadata.yaml")
        if not candidate.is_symlink() and candidate.is_file()
    )


def _target(document: Path, value: str) -> Path | None:
    try:
        parsed = urlsplit(value)
    except ValueError:
        return None
    if parsed.scheme or parsed.netloc or not parsed.path:
        return None
    path = unquote(parsed.path)
    if path.startswith("/"):
        return Path(posixpath.normpath(path.lstrip("/")))
    return Path(posixpath.normpath((document.parent / path).as_posix()))


def inspect_move(repository_root: Path, plan: MovePlan) -> MoveImpact:
    """Report conventional URLs, simple links and external metadata ancestors."""
    root = checked_directory(repository_root)
    notebook = checked_directory(root / NOTEBOOK_ROOT)
    source = Path(NOTEBOOK_ROOT) / select_entry(notebook, plan.source).path
    if (
        plan.destination.is_absolute()
        or not plan.destination.parts
        or ".." in plan.destination.parts
        or plan.destination.is_relative_to(plan.source)
    ):
        raise ValueError("Invalid relocation destination")
    destination = Path(NOTEBOOK_ROOT) / plan.destination
    checked_directory(root / destination.parent)
    if (root / destination).exists() or (root / destination).is_symlink():
        raise FileExistsError(root / destination)
    urls: list[UrlChange] = []
    references: list[ReferenceHint] = []
    for directory, subdirs, files in root.walk(follow_symlinks=False):
        subdirs[:] = sorted(
            name
            for name in subdirs
            if not name.startswith(".")
            and name not in _EXCLUDED
            and not (directory / name).is_symlink()
        )
        for name in sorted(files):
            file = directory / name
            if (
                file.is_symlink()
                or not file.is_file()
                or file.suffix not in {".qmd", ".md"}
            ):
                continue
            relative = file.relative_to(root)
            inside = relative.is_relative_to(source)
            moved = destination / relative.relative_to(source) if inside else relative
            if inside and name == "index.qmd":
                urls.append(
                    UrlChange(
                        "/" + quote(relative.with_suffix(".html").as_posix()),
                        "/" + quote(moved.with_suffix(".html").as_posix()),
                    )
                )
            for number, line in enumerate(
                file.read_text(encoding="utf-8-sig").splitlines(), 1
            ):
                for match in _LINK.finditer(line):
                    value = next(group for group in match.groups() if group is not None)
                    target = _target(relative, value)
                    if target is None:
                        continue
                    if not inside and target.is_relative_to(source):
                        references.append(
                            ReferenceHint(relative, number, value, "incoming")
                        )
                    elif inside:
                        expected = (
                            destination / target.relative_to(source)
                            if target.is_relative_to(source)
                            else target
                        )
                        if _target(moved, value) != expected:
                            references.append(
                                ReferenceHint(relative, number, value, "outgoing")
                            )
    return MoveImpact(
        tuple(sorted(urls, key=lambda item: item.before)),
        tuple(references),
        _metadata(root, root / source),
        _metadata(root, root / destination),
    )
