"""Repository-local configuration; no filesystem writes or shell evaluation."""

import os
import re
import tomllib
from dataclasses import dataclass
from pathlib import Path
from typing import cast

XDG_NAMES = {
    "desktop": "DESKTOP",
    "downloads": "DOWNLOAD",
    "documents": "DOCUMENTS",
    "pictures": "PICTURES",
    "music": "MUSIC",
    "videos": "VIDEOS",
    "templates": "TEMPLATES",
    "publicshare": "PUBLICSHARE",
}
DEFAULT_TYPES = {
    "image": (".jpg", ".jpeg", ".png", ".webp", ".tif", ".tiff", ".gif"),
    "video": (".mp4", ".mov", ".webm"),
    "project": (".xs", ".3mf"),
    "artwork": (".svg",),
}


@dataclass(frozen=True)
class Source:
    path: str | None = None
    xdg: str | None = None


@dataclass(frozen=True)
class StudioConfig:
    root: Path
    sources: dict[str, Source]
    extensions: dict[str, str]
    loaded_from: Path | None


def _table(value: object, label: str) -> dict[str, object]:
    if not isinstance(value, dict):
        raise ValueError(f"{label} must be a table")
    return cast(dict[str, object], value)


def _parse(root: Path, raw: dict[str, object], origin: Path | None) -> StudioConfig:
    sources: dict[str, Source] = {}
    for name, value in _table(raw.get("sources", {}), "sources").items():
        if not re.fullmatch(r"[A-Za-z0-9_-]+", name):
            raise ValueError(f"Invalid source alias: {name}")
        spec = _table(value, f"sources.{name}")
        if set(spec) == {"path"}:
            path = spec["path"]
            if not isinstance(path, str) or not path.strip() or "\0" in path:
                raise ValueError(f"Invalid path for source {name}")
            sources[name] = Source(path=path)
        elif set(spec) == {"xdg"}:
            xdg = spec["xdg"]
            if not isinstance(xdg, str) or xdg not in XDG_NAMES.values():
                raise ValueError(f"Invalid XDG directory for source {name}")
            sources[name] = Source(xdg=xdg)
        else:
            raise ValueError(f"Source {name} requires exactly one of path or xdg")
    resource = _table(raw.get("resource", {}), "resource")
    extensions = {ext: kind for kind, exts in DEFAULT_TYPES.items() for ext in exts}
    overrides: dict[str, str] = {}
    for kind, value in _table(resource.get("types", {}), "resource.types").items():
        if not kind.strip() or not isinstance(value, list):
            raise ValueError(f"Invalid resource type: {kind}")
        for ext in cast(list[object], value):
            if not isinstance(ext, str) or not re.fullmatch(r"\.[A-Za-z0-9]+", ext):
                raise ValueError(f"Invalid extension for {kind}: {ext}")
            key = ext.lower()
            if key in overrides and overrides[key] != kind:
                raise ValueError(f"Conflicting extension: {key}")
            overrides[key] = kind
    extensions.update(overrides)
    return StudioConfig(root, sources, extensions, origin)


def load_config(repository_root: Path) -> StudioConfig:
    root = repository_root.resolve(strict=True)
    if not root.is_dir():
        raise ValueError(f"Not a repository directory: {root}")
    path = root / "studio.toml"
    try:
        with path.open("rb") as stream:
            raw = tomllib.load(stream)
    except FileNotFoundError:
        if path.is_symlink():
            raise ValueError(f"Unavailable configuration: {path}") from None
        return _parse(root, {}, None)
    except (OSError, ValueError) as exc:
        raise ValueError(f"{path}: {exc}") from exc
    try:
        return _parse(root, raw, path)
    except ValueError as exc:
        raise ValueError(f"{path}: {exc}") from exc


def _xdg_directory(name: str) -> Path:
    home = Path.home()
    config_home = Path(os.environ.get("XDG_CONFIG_HOME") or home / ".config")
    if not config_home.is_absolute():
        config_home = home / ".config"
    path = config_home / "user-dirs.dirs"
    try:
        lines = path.read_text(encoding="utf-8").splitlines()
    except FileNotFoundError:
        raise ValueError(f"XDG directory {name} not configured: {path}") from None
    for line in lines:
        match = re.fullmatch(r"\s*XDG_" + name + r'_DIR="([^"\n]*)"\s*', line)
        if match:
            value = match[1]
            if value == "$HOME" or value.startswith("$HOME/"):
                value = str(home) + value[5:]
            if "$" in value or "`" in value or "\\" in value:
                raise ValueError(f"Unsupported XDG path: {value}")
            result = Path(value)
            if result.is_absolute():
                return result
            raise ValueError(f"Invalid XDG directory: {value}")
    raise ValueError(f"XDG directory {name} not configured: {path}")


def resolve_source(config: StudioConfig, source: str) -> Path:
    if source in config.sources:
        spec = config.sources[source]
        if spec.path is not None:
            directory = Path(spec.path).expanduser()
        elif spec.xdg is not None:
            directory = _xdg_directory(spec.xdg)
        else:
            raise ValueError(f"Invalid source: {source}")
    elif source in XDG_NAMES:
        directory = _xdg_directory(XDG_NAMES[source])
    elif "/" in source or source in {".", "..", "~"}:
        directory = Path(source).expanduser()
    else:
        raise ValueError(f"Unknown source: {source}; use ./ for relative paths")
    directory = config.root / directory
    try:
        directory = directory.resolve(strict=True)
        if not directory.is_dir():
            raise ValueError(f"Unavailable source directory: {directory}")
    except OSError as exc:
        raise ValueError(f"Unavailable source directory: {directory}") from exc
    return directory


def classify(config: StudioConfig, filename: Path) -> str:
    return config.extensions.get(filename.suffix.lower(), "file")
