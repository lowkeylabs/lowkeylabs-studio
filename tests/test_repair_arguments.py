from pathlib import Path

import pytest

from lowkey_studies.repair_arguments import assignments


def test_types(tmp_path: Path) -> None:
    assert assignments(
        ("title=123", "draft=false", 'categories=[Study, "Laser: UV"]'), tmp_path
    ) == {"title": "123", "draft": False, "categories": ["Study", "Laser: UV"]}


@pytest.mark.parametrize("args", [("bad",), ("x=1", "x=2"), ("studio-resources=[]",)])
def test_invalid(tmp_path: Path, args: tuple[str, ...]) -> None:
    with pytest.raises(ValueError):
        assignments(args, tmp_path)
