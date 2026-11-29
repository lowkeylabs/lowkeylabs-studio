"""Non-destructive comparisons within a single canvas and operation context."""

import json
from dataclasses import dataclass

from lowkey_xs.models import Configuration
from lowkey_xs.parameters import parameter_applicability
from lowkey_xs.records import Record


@dataclass(frozen=True)
class Comparison:
    indices: tuple[int, ...]
    common: Record
    varying: tuple[str, ...]
    rows: tuple[Record, ...]
    equivalent: tuple[tuple[int, ...], ...]


def compare(configurations: tuple[Configuration, ...]) -> tuple[Comparison, ...]:
    """Group comparable operations; retain unknown values and native identities.

    Equivalence is conservative: all retained fields must match, including
    undetermined fields. Indices are one-based within the supplied canvas.
    """
    groups: dict[tuple[object, ...], list[int]] = {}
    for i, config in enumerate(configurations):
        key = (
            config.operation,
            config.laser_id,
            config.technology,
            config.nominal_power_w,
        )
        groups.setdefault(key, []).append(i)
    result: list[Comparison] = []
    for indices in groups.values():
        keys = sorted({k for i in indices for k in configurations[i].values})
        rows: list[Record] = []
        for i in indices:
            c = configurations[i]
            row: Record = {}
            for k in keys:
                state = parameter_applicability(k, c.values, c.technology, c.operation)
                if state == "inapplicable":
                    row[k] = {"state": state}
                elif k not in c.values:
                    row[k] = {"state": "missing"}
                else:
                    row[k] = {"state": state, "value": c.values[k]}
            rows.append(row)
        common = {
            k: rows[0][k]
            for k in keys
            if all(
                json.dumps(r[k], sort_keys=True)
                == json.dumps(rows[0][k], sort_keys=True)
                for r in rows
            )
        }
        varying = tuple(k for k in keys if k not in common)
        equivalents: list[list[int]] = []
        for j, row in enumerate(rows):
            for members in equivalents:
                if json.dumps(row, sort_keys=True) == json.dumps(
                    rows[indices.index(members[0] - 1)], sort_keys=True
                ):
                    members.append(indices[j] + 1)
                    break
            else:
                equivalents.append([indices[j] + 1])
        result.append(
            Comparison(
                tuple(i + 1 for i in indices),
                common,
                varying,
                tuple({k: r[k] for k in varying} for r in rows),
                tuple(tuple(m) for m in equivalents),
            )
        )
    return tuple(result)
