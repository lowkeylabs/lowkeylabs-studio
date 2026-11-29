# Phase 8.8 acceptance

Base: 51841a1e717bc68a3106d74c702595f959c3af1e.

Supported scope: v2 directory archives, active device, LASER_PLANE,
LASER_FIXTURE, FREE_COMBINATION and INNER_LASER; six native regression
fixtures. Unknown modes fail explicitly. Layer visibility uses the observed
layerTag/layerData relationship and explicit false flags; hidden-layer behavior
is tested synthetically, not independently verified in Studio. Resource checks
cover resources/ paths and SVG bucket data entries; component references are
already read during traversal. No geometry reconstruction, cryptographic
resource validation, image decoding or general multi-device support is claimed.
Diagnostics retain their existing strings; diagnostic_severity classifies
inactive bindings as informational and other messages as warnings. Extraction
errors remain exceptions. Unknown parameter units and applicability remain
explicitly unresolved. No physical equivalence or execution is inferred.

Verification: 24 extraction/comparison tests passed on a reconstructed local
snapshot under Python 3.13.5. Reporting tests could not run because the current
reporting package was not present locally. Full locked tests, Ruff, Pyright and
manual inspection remain required. Run python apply-phase8.8-docs.py
from the repository root; review the diff. Do not close Phase 8 until accepted.

Deferred: material recipes, Atomm submission, mobile evidence capture, legacy
formats, automatic grid recognition, semantic fingerprints across projects.
