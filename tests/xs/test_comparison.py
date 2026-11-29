from lowkey_xs.comparison import compare
from lowkey_xs.models import Configuration
from lowkey_xs.records import Record


def config(values: Record, laser: str = "55@co2") -> Configuration:
    return Configuration("VECTOR_CUTTING", laser, "co2", 55, values, values, ("a",))


def test_comparison() -> None:
    a = config({"power": 20, "speed": 30, "frequency": 40})
    b = config({"power": 30, "speed": 30, "frequency": 50})
    c = config({"power": 20, "speed": 30, "frequency": 60})
    (group,) = compare((a, b, c))
    assert group.varying == ("power",)
    assert group.equivalent == ((1, 3), (2,))
    assert group.common["frequency"] == {"state": "inapplicable"}
    assert a.values["frequency"] == 40


def test_unknown_and_missing() -> None:
    a = config({"unknown": None})
    b = config({})
    (group,) = compare((a, b))
    assert group.varying == ("unknown",)
    assert group.equivalent == ((1,), (2,))
    assert group.rows[1]["unknown"] == {"state": "missing"}
    assert len(compare((a, config({}, "other")))) == 2
    assert compare(()) == ()
