"""Resolve current bindings without substituting fabrication defaults."""

import json

from lowkey_xs.models import Artwork, Configuration
from lowkey_xs.records import Record, record, sequence, string
from lowkey_xs.technologies import LASERS


def resolve(
    mode: Record,
    profiles: Record,
    artwork: tuple[Artwork, ...],
) -> tuple[tuple[Configuration, ...], tuple[str, ...], tuple[str, ...]]:
    current = {a.id: a for a in artwork}
    ignored = {string(i) for i in sequence(mode.get("ignoredDisplayIds") or [])}
    excluded = {
        a.id
        for a in artwork
        if not a.visible or a.id in ignored or any(p in ignored for p in a.parents)
    }
    patches = record(mode.get("patches") or {})
    resolved: dict[str, tuple[str, Record]] = {}
    diagnostics: list[str] = []
    for item in sequence(mode.get("bindings") or []):
        binding = record(item)
        ids = [string(i) for i in sequence(binding.get("displayIds") or [])]
        live = [i for i in ids if i in current and i not in excluded]
        if not live:
            diagnostics.append(f"Inactive binding: {binding.get('bindingId')}")
            continue
        if any(i not in current for i in ids):
            diagnostics.append(f"Partially stale binding: {binding.get('bindingId')}")
        profile = record(profiles.get(string(binding.get("baseProfileId"))))
        operation = string(profile.get("processingType"))
        values = record(profile.get("values")).copy()
        for patch in sequence(binding.get("patchIds") or []):
            values.update(record(record(patches.get(string(patch))).get("overrides")))
        for ident in live:
            if ident in resolved and resolved[ident] != (operation, values):
                raise ValueError(f"Conflicting bindings for {ident}")
            resolved[ident] = (operation, values)
    grouped: dict[str, list[str]] = {}
    for ident, (op, values) in resolved.items():
        key = json.dumps([op, values], sort_keys=True)
        grouped.setdefault(key, []).append(ident)
    configs: list[Configuration] = []
    for ids in grouped.values():
        op, values = resolved[ids[0]]
        laser = values.get("laser")
        laser_id = laser if isinstance(laser, str) else None
        tech, watts = LASERS.get(laser_id or "", (None, None))
        if op == "INK_PRINT":
            tech, watts = "inkjet", None
        elif tech is None:
            diagnostics.append(f"Unknown laser: {laser_id}")
        applicable = values.copy()
        if tech in ("co2", "diode", "inkjet"):
            for field in ("frequency", "pulseWidth"):
                applicable.pop(field, None)
        if values.get("defocus") is False:
            applicable.pop("defocus_distance", None)
        if values.get("enableKerf") is False:
            applicable.pop("kerfDistance", None)
        configs.append(
            Configuration(
                op, laser_id, tech, watts, values, applicable, tuple(sorted(ids))
            )
        )
    for ident in sorted(current.keys() - resolved.keys() - excluded):
        diagnostics.append(f"Unbound artwork: {ident}")
    return tuple(configs), tuple(sorted(excluded)), tuple(diagnostics)
