"""Compact comparison projection for inspection consumers."""

from lowkey_studies.reporting import render_text
from lowkey_xs import Canvas, Project, compare
from lowkey_xs.parameters import parameter_definition
from lowkey_xs.records import Record, record, sequence


def comparison_report(canvas: Canvas) -> list[dict[str, object]]:
    result: list[dict[str, object]] = []
    for group in compare(canvas.configurations):
        fields = (*group.common, *group.varying)
        labels: dict[str, object] = {}
        for field in fields:
            definition = parameter_definition(field)
            if definition is not None:
                labels[field] = {"label": definition.label, "unit": definition.unit}
        result.append(
            {
                "configuration_indices": group.indices,
                "common": group.common,
                "varying": group.varying,
                "rows": group.rows,
                "equivalent": group.equivalent,
                "parameter_definitions": labels,
            }
        )
    return result


def compact_text(project: Project, data: Record) -> str:
    """Render repeated comparable settings once; keep native indices visible."""
    canvases = sequence(data["canvases"])
    for canvas, item in zip(project.canvases, canvases, strict=True):
        fields = record(item)
        groups = compare(canvas.configurations)
        if not any(len(g.indices) > 1 for g in groups):
            fields.pop("comparisons", None)
            continue
        fields.pop("comparisons", None)
        fields.pop("configurations", None)
        blocks: list[Record] = []
        for group in groups:
            c = canvas.configurations[group.indices[0] - 1]
            visible = tuple(
                k for k in group.varying if parameter_definition(k) is not None
            )
            block: Record = {
                "operation": c.operation,
                "technology": c.technology,
                "nominal_power_w": c.nominal_power_w,
                "Common settings": {
                    _heading(k): _cell(v)
                    for k, v in group.common.items()
                    if record(v).get("state") != "inapplicable"
                    and parameter_definition(k) is not None
                },
                "Columns": " | ".join(
                    ("Configuration", "Objects", *(_heading(k) for k in visible))
                ),
                "Rows": [
                    " | ".join(
                        (
                            str(i),
                            str(len(canvas.configurations[i - 1].display_ids)),
                            *(_cell(row[k]) for k in visible),
                        )
                    )
                    for i, row in zip(group.indices, group.rows, strict=True)
                ],
            }
            block["Other varying fields"] = [
                k for k in group.varying if k not in visible
            ]
            blocks.append(block)
        fields["configurations"] = blocks
    output = render_text(data)
    if " (?)" in output:
        output += "\n\n(?) = applicability undetermined."
    return output


def _heading(key: str) -> str:
    definition = parameter_definition(key)
    if definition is None:
        return key
    if key in {"bitmapMode", "bitmapEngraveMode", "compensationStrength"}:
        return definition.label
    return f"{definition.label} ({definition.unit or 'unit unverified'})"


def _cell(value: object) -> str:
    cell = record(value)
    state = cell["state"]
    if "value" not in cell:
        return str(state)
    suffix = " (?)" if state == "undetermined" else ""
    return f"{cell['value']}{suffix}"
