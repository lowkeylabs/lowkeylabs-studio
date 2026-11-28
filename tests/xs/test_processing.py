import pytest

from lowkey_xs import Artwork
from lowkey_xs.processing import resolve
from lowkey_xs.records import Record


def test_conflicting_bindings() -> None:
    profiles: Record = {
        "p": {
            "processingType": "VECTOR_ENGRAVING",
            "values": {},
        },
        "q": {
            "processingType": "VECTOR_CUTTING",
            "values": {},
        },
    }
    mode: Record = {
        "bindings": [
            {"baseProfileId": "p", "displayIds": ["a"]},
            {"baseProfileId": "q", "displayIds": ["a"]},
        ],
    }
    with pytest.raises(ValueError, match="Conflicting"):
        resolve(mode, profiles, (Artwork("a", {}, (), True),))
