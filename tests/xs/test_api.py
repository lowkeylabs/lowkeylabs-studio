from pathlib import Path

import lowkey_xs
from lowkey_studies.project_identity import read_project_id


def test_public_api(xs_path: Path) -> None:
    assert read_project_id is lowkey_xs.read_project_id
    assert lowkey_xs.read_project_id(xs_path) == "p"
    assert isinstance(lowkey_xs.extract_project(xs_path), lowkey_xs.Project)
