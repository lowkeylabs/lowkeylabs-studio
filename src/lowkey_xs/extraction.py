"""Consolidated read-only extraction interface."""

from pathlib import Path
from zipfile import BadZipFile

from lowkey_xs.archive import XSArchive
from lowkey_xs.materials import resolve_material
from lowkey_xs.metadata import read_metadata
from lowkey_xs.models import Canvas, Project
from lowkey_xs.processing import resolve
from lowkey_xs.records import record, sequence, string
from lowkey_xs.structure import read_artwork
from lowkey_xs.validation import validate_resources


def extract_project(path: Path) -> Project:
    try:
        with XSArchive(path) as archive:
            metadata = read_metadata(archive)
            raw = metadata.raw
            device_id = string(raw.get("activeDeviceId"))
            device = archive.object(f"devices/device-{device_id}.json")
            profiles = record(archive.object("profiles.json").get("profiles"))
            processing = record(device.get("processing"))
            materials = record(
                record(device.get("customProjectData") or {}).get("materialNameMap")
                or {}
            )
            vectors = validate_resources(archive)
            canvases: list[Canvas] = []
            for value in sequence(record(raw.get("modules")).get("canvases")):
                cid = string(value)
                meta = archive.object(f"canvases/{cid}.json")
                artwork = read_artwork(archive, cid, meta)
                vectors(artwork)
                proc = record(processing.get(cid))
                mode_name = string(proc.get("activeMode"))
                if mode_name not in {
                    "LASER_PLANE",
                    "LASER_FIXTURE",
                    "FREE_COMBINATION",
                    "INNER_LASER",
                }:
                    raise ValueError(f"Unsupported processing mode: {mode_name}")
                mode = record(record(proc.get("modes")).get(mode_name))
                data = record(mode.get("data") or {})
                material, diagnostics = resolve_material(materials, cid, data)
                configs, excluded, issues = resolve(mode, profiles, artwork)
                inactive, _, _ = resolve(mode, profiles, artwork, inactive=True)
                canvases.append(
                    Canvas(
                        cid,
                        meta,
                        artwork,
                        mode_name,
                        data,
                        material,
                        configs,
                        excluded,
                        diagnostics + issues,
                        inactive,
                    )
                )
            return Project(
                metadata,
                device,
                tuple(canvases),
                tuple(
                    n
                    for n in archive.names
                    if n.startswith("resources/") and not n.endswith("/")
                ),
            )
    except (BadZipFile, ValueError, RuntimeError, NotImplementedError) as exc:
        raise ValueError(f"Invalid XS project {path}: {exc}") from exc
