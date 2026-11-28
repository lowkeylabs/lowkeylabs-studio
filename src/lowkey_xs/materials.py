"""Resolve canvas material metadata without inventing names."""

from lowkey_xs.records import Record, record


def resolve_material(
    materials: Record, cid: str, data: Record
) -> tuple[Record, tuple[str, ...]]:
    material = record(materials.get(cid) or {}).copy()
    diagnostics: tuple[str, ...] = ()
    if material and material.get("id") != data.get("material"):
        diagnostics = ("Material mapping conflicts with mode material",)
        material = {}
    material["id"] = data.get("material")
    return material, diagnostics
