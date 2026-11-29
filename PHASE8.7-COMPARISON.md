# Slice 8.7 — configuration comparison and compact reporting

Base: e4207c9e6e63765a94313baac456d9ab7cab6bf3.

Compare configurations within a single canvas, partitioned by operation and
native laser identity, technology and nominal wattage. Common and varying
fields distinguish missing, inapplicable, applicable and undetermined values.
Equivalence means equality of retained values and states, not proven physical
interchangeability. Unknown fields prevent optimistic merging. Native records,
configuration indices and artwork associations remain intact. No grid inference.

Summary JSON retains the previous configuration list and adds comparison groups.
Summary text uses compact rows for repeated operation groups; known parameter
labels and units come from the shared vocabulary. A question mark denotes
undetermined applicability. Unrecognized varying fields are listed by name;
inspect detail or summary JSON for their values. Single-configuration reports
retain their existing format. Summary material names use English when present;
detail/raw preserve translations. Unicode strings are not transcoded; JSON
continues using ASCII escapes. Terminal encoding issues remain to be verified.

## Proposed minimal foundational edits (not applied automatically)

CHANGEPLAN: append 8.5 read-only inspection, 8.6 parameter semantics and permanent
native fixtures, 8.7 semantic comparison and compact reporting, 8.8 final
validation and acceptance. Keep acceptance checkboxes open until reviewed.
ARCHITECTURE: document lowkey_xs as independent read-only extraction/comparison
package, with lowkey_studies owning report presentation and maintenance.
DEFINITIONS: distinguish resolved settings, applicability states and conservative
semantic equivalence (within a canvas/operation context, not physical equality).
README: add src/lowkey_xs and tests/assets to layout; document
`make inspect-project SOURCE=path LEVEL=summary FORMAT=text` and summary/detail/raw.
Remove obsolete initialization status only after confirming current collection.
PROMPTS: unchanged. Defer community publication, recipe selection and mobile capture.

## Verification

Run `make format` followed by `make verify` in the locked checkout. The delivery
was developed against the reviewed HEAD sources and tested for comparison and
native extraction using the earlier local 8.6 snapshot under Python 3.13.5.
The exact current renderer was inspected remotely but not executed locally;
full reporting tests, Ruff, Pyright and locked Python 3.14 remain outstanding.
No native assets or existing foundational documents are overwritten.
