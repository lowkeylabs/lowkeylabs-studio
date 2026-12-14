"""Current artwork and saved processing state regression contracts."""

from pathlib import Path

from lowkey_xs import Artwork, extract_project
from lowkey_xs.processing import resolve
from lowkey_xs.records import Record


def test_current_states() -> None:
    profiles: Record = {
        "p": {"processingType": "INK_PRINT", "values": {"colorDensity": 50}}
    }
    mode: Record = {
        "ignoredDisplayIds": ["parent"],
        "patches": {"q": {"overrides": {"colorDensity": 100}}},
        "bindings": [
            {
                "baseProfileId": "p",
                "displayIds": ["a", "b", "c", "deleted"],
                "patchIds": ["q"],
            },
            {"shadowOf": "primary", "displayIds": ["a"]},
        ],
    }
    artwork = (
        Artwork("a", {}, (), True),
        Artwork("b", {}, ("parent",), True),
        Artwork("c", {}, (), False),
    )
    active, excluded, _ = resolve(mode, profiles, artwork)
    inactive, _, _ = resolve(mode, profiles, artwork, inactive=True)
    assert excluded == ("b", "c")
    assert [(c.state, c.display_ids) for c in active + inactive] == [
        ("enabled", ("a",)),
        ("ignored", ("b",)),
        ("hidden", ("c",)),
    ]
    assert all(c.technology == "inkjet" for c in active + inactive)
    assert all(c.values["colorDensity"] == 100 for c in active + inactive)


def test_tk_shield() -> None:
    path = Path(__file__).resolve().parents[1] / "assets" / "tk-shield.xs"
    before = path.read_bytes()
    sticker, coaster = extract_project(path).canvases
    assert sticker.raw["title"] == "Sticker"
    assert coaster.raw["title"] == "Coaster"
    assert len(sticker.configurations) == 1
    cut = sticker.configurations[0]
    assert (cut.operation, cut.nominal_power_w) == ("VECTOR_CUTTING", 20)
    assert (cut.values["power"], cut.values["speed"]) == (70, 10)
    assert len(sticker.inactive_configurations) == 1
    printing = sticker.inactive_configurations[0]
    assert (printing.operation, printing.technology, printing.state) == (
        "INK_PRINT",
        "inkjet",
        "ignored",
    )
    assert len(printing.display_ids) == 5
    assert printing.values["colorDensity"] == 100

    assert len(coaster.inactive_configurations) == 1
    hidden = coaster.inactive_configurations[0]
    assert hidden.state == "hidden"
    assert hidden.operation == "FILL_VECTOR_ENGRAVING"
    assert hidden.technology == "diode"
    assert hidden.nominal_power_w == 10
    assert hidden.values["power"] == 14
    assert hidden.values["speed"] == 200
    assert hidden.values["density"] == 160
    assert len(hidden.display_ids) == 3
    assert set(hidden.display_ids) == set(coaster.excluded_ids)

    assert {
        (c.operation, c.nominal_power_w, c.values["power"], c.values["speed"])
        for c in coaster.configurations
    } == {
        ("FILL_VECTOR_ENGRAVING", 10, 14, 200),
        ("VECTOR_ENGRAVING", 10, 16, 70),
    }
    assert path.read_bytes() == before
