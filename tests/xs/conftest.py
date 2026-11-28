import json
from pathlib import Path
from zipfile import ZipFile

import pytest


@pytest.fixture
def xs_path(tmp_path: Path) -> Path:
    path = tmp_path / "test.xs"
    records = {
        "project.json": {
            "projectId": "p",
            "activeDeviceId": "d",
            "modules": {"canvases": ["c"]},
            "cover": "resources/cover.png",
        },
        "meta/description.json": {"description": "Synthetic"},
        "meta/notes.json": {
            "note": "Test",
            "noteAutoPopup": True,
            "noteRemindBeforeProcess": True,
        },
        "canvases/c.json": {"chunkLayout": {"chunkIndexes": [0, 1]}},
        "canvases/c/displays-0.json": {
            "displays": [{"id": "a"}, {"id": "b", "visible": False}]
        },
        "canvases/c/displays-1.json": {"displays": [{"id": "c"}, {"id": "d"}]},
        "profiles.json": {
            "profiles": {
                "p": {
                    "processingType": "VECTOR_ENGRAVING",
                    "values": {"laser": "55@co2", "power": 1},
                }
            }
        },
        "devices/device-d.json": {
            "processing": {
                "c": {
                    "activeMode": "LASER_PLANE",
                    "modes": {
                        "LASER_PLANE": {
                            "ignoredDisplayIds": ["c"],
                            "data": {"material": 7},
                            "patches": {
                                "x": {"overrides": {"laser": "5@uv", "power": 20}},
                                "y": {"overrides": {"power": 30}},
                            },
                            "bindings": [
                                {
                                    "baseProfileId": "p",
                                    "displayIds": ["a", "b", "c"],
                                    "patchIds": ["x", "y"],
                                },
                                {"baseProfileId": "p", "displayIds": ["d"]},
                                {"displayIds": ["obsolete"]},
                            ],
                        }
                    },
                }
            }
        },
    }
    with ZipFile(path, "w") as z:
        z.writestr(".format", "v2")
        z.writestr("resources/cover.png", b"preview")
        for name, value in records.items():
            z.writestr(name, json.dumps(value))
    return path
