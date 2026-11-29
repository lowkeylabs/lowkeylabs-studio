import json
from pathlib import Path
from zipfile import ZipFile

import pytest

from lowkey_xs import extract_project
from lowkey_xs.diagnostics import diagnostic_severity
from lowkey_xs.records import record, sequence, string

ROOT = Path(__file__).resolve().parents[2]


def rewrite(path: Path, member: str, value: object) -> None:
    with ZipFile(path) as archive:
        entries = {name: archive.read(name) for name in archive.namelist()}
    entries[member] = json.dumps(value).encode()
    with ZipFile(path, "w") as archive:
        for name, content in entries.items():
            archive.writestr(name, content)


def test_hidden_layer(xs_path: Path) -> None:
    rewrite(
        xs_path,
        "canvases/c.json",
        {
            "chunkLayout": {"chunkIndexes": [0, 1]},
            "layerData": {"black": {"visible": False}},
        },
    )
    rewrite(
        xs_path,
        "canvases/c/displays-0.json",
        {
            "displays": [
                {"id": "a", "layerTag": "black"},
                {"id": "b", "visible": False},
            ],
        },
    )
    canvas = extract_project(xs_path).canvases[0]
    assert canvas.excluded_ids == ("a", "b", "c")
    assert canvas.configurations[0].display_ids == ("d",)


@pytest.mark.parametrize(
    ("extra", "message"),
    [
        ({"resourcePath": "resources/missing.png"}, "Missing artwork resource"),
        (
            {"vectorRef": {"bucketType": "svg", "vectorHash": "missing"}},
            "Missing vector resource",
        ),
    ],
)
def test_missing_resource(
    xs_path: Path, extra: dict[str, object], message: str
) -> None:
    rewrite(
        xs_path,
        "canvases/c/displays-0.json",
        {
            "displays": [{"id": "a", **extra}],
        },
    )
    before = xs_path.read_bytes()
    with pytest.raises(ValueError, match=message):
        extract_project(xs_path)
    assert xs_path.read_bytes() == before


def test_unknown_mode(xs_path: Path) -> None:
    rewrite(
        xs_path,
        "devices/device-d.json",
        {
            "processing": {"c": {"activeMode": "UNKNOWN", "modes": {"UNKNOWN": {}}}},
        },
    )
    with pytest.raises(ValueError, match="Unsupported processing mode"):
        extract_project(xs_path)


def test_diagnostics() -> None:
    assert diagnostic_severity("Inactive binding: a") == "info"
    assert diagnostic_severity("Unbound artwork: a") == "warning"
    assert diagnostic_severity("Future diagnostic") == "warning"


def test_sticker_relationships() -> None:
    path = ROOT / "studies/sample-created_by/created_by.xs"
    canvas = extract_project(path).canvases[0]
    technology = {i: c.technology for c in canvas.configurations for i in c.display_ids}
    groups = record(canvas.raw["groupData"])
    stickers = [
        record(g) for g in groups.values() if record(g).get("mode") == "sticker"
    ]
    assert len(stickers) == 9
    seen: set[str] = set()
    for group in stickers:
        sticker = record(group["sticker"])
        sources = [string(i) for i in sequence(sticker["sourceIds"])]
        derived = record(sticker["derived"])
        edge = string(derived["edgeFillId"])
        outlines = sequence(derived["outlines"])
        assert len(sources) == 3
        assert len(outlines) == 1
        cut = string(record(outlines[0])["displayId"])
        assert all(technology[i] == "inkjet" for i in [*sources, edge])
        assert technology[cut] == "diode"
        ids = {*sources, edge, cut}
        assert len(ids) == 5
        assert not seen.intersection(ids)
        seen.update(ids)
    assert seen == set(technology)
