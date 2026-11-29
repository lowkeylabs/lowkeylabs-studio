from pathlib import Path

from lowkey_studies.inspection import inspect_project

ROOT = Path(__file__).resolve().parents[2]


def test_native_compact() -> None:
    path = ROOT / "tests/assets/test-x1-multi.xs"
    before = path.read_bytes()
    text = inspect_project(path, "summary", "text")
    assert "Common settings" in text
    assert "Configuration | Objects" in text
    assert "Brown PU Leather" in text
    assert text == inspect_project(path, "summary", "text")
    assert path.read_bytes() == before
    assert '"comparisons"' in inspect_project(path, "summary", "json")
    assert '"display_ids"' in inspect_project(path, "detail", "json")
