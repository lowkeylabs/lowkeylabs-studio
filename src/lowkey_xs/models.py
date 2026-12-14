"""Typed extraction results; native records retain uninterpreted fields."""

from dataclasses import dataclass

from lowkey_xs.records import Record


@dataclass(frozen=True)
class Metadata:
    raw: Record
    format_version: str
    description: Record
    notes: Record
    persistence: Record
    cover: bytes | None


@dataclass(frozen=True)
class Artwork:
    id: str
    raw: Record
    parents: tuple[str, ...]
    visible: bool


@dataclass(frozen=True)
class Configuration:
    operation: str
    laser_id: str | None
    technology: str | None
    nominal_power_w: int | None
    values: Record
    applicable: Record
    display_ids: tuple[str, ...]
    state: str = "enabled"


@dataclass(frozen=True)
class Canvas:
    id: str
    raw: Record
    artwork: tuple[Artwork, ...]
    mode: str
    mode_data: Record
    material: Record
    configurations: tuple[Configuration, ...]
    excluded_ids: tuple[str, ...]
    diagnostics: tuple[str, ...]
    inactive_configurations: tuple[Configuration, ...] = ()


@dataclass(frozen=True)
class Project:
    metadata: Metadata
    device: Record
    canvases: tuple[Canvas, ...]
    resources: tuple[str, ...]
