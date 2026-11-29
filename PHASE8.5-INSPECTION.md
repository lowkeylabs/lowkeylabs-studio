# Slice 8.5 — XS inspection

Base HEAD inspected: f6d0d25d881e5ad4cad758cd9fe90e94aa86b44c.

Run `uv run --locked lks inspect-project path/to/project.xs` or
`make inspect-project SOURCE="path/to/project.xs" LEVEL=detail FORMAT=json`.
Levels: summary, detail, raw. Formats: text, json. Raw means retained native
records, not an exhaustive archive dump. Cover bytes are omitted. Settings
retain native keys and values without inferred units. Detail/raw can expose
private notes and artwork; review before sharing. No files are written.

Proposed CHANGEPLAN addition (leave unchecked until accepted):

- [ ] 8.5 Add explicit read-only XS inspection CLI and Makefile target with
  summary/detail/raw levels, text/JSON output, diagnostics and regression tests.

README should document these commands and the sibling lowkey_xs package.
Architecture: reporting belongs to lowkey_studies.inspection; extraction stays
in lowkey_xs. Existing extraction limitations remain. Makefile lint no longer
uses --fix so verify does not modify source. No dependency changes.

Verification: seven new tests passed in a reconstructed local environment.
Partial regression run: 34 passed, one failed because distribution metadata was
not installed in the reconstructed environment; not a full HEAD checkout.
Locked Python 3.14, Ruff and Pyright require maintainer verification.
