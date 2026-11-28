from lowkey_xs.materials import resolve_material


def test_conflicting_material() -> None:
    material, diagnostics = resolve_material({"c": {"id": 1}}, "c", {"material": 2})
    assert material == {"id": 2}
    assert diagnostics
