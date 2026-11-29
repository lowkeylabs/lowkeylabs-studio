# Slice 8.6 — parameter semantics and native regression baseline

Base: 8da9596ae3e4ddf6a9446809e39bf12d64088eff.

This delivery introduces a conservative parameter vocabulary and three-state
applicability function in lowkey_xs.parameters. Configuration.values remains
unchanged. Configuration.applicable is a compatibility projection: it excludes
known inapplicable fields but retains undetermined fields. It is not a claim
that every retained parameter is applicable. No grouping or report changes.

Units for power, speed, repeat, density, DPI and frequency follow the established
studio terminology and observed density/DPI relationship. Pulse width, dot
exposure duration, air assist, layer height, kerf and defocus units remain unset
pending independent Studio UI verification. Conditional false flags suppress
associated dependent settings, including ramp and depth compensation; missing
flags do not imply false. Dot-mode speed/density applicability remains unresolved.
No numeric conversion or fabrication defaults are introduced.

Six permanent fixtures replace optional environment-based native tests. The
three new X1 files were verified against committed Git blob hashes. Native tests
assert counts, exclusions, unique configured IDs, material relationships,
selected overrides, project identity and inner engraving. The optional private
Baird cat fixture is no longer a default regression input.

Verification: 16 tests passed in tests/xs using Python 3.13.5 and the earlier
Phase 8 package snapshot with these changes, not a full locked HEAD checkout.
Ruff, Pyright, Python 3.14 and full repository tests remain to be run. Run
`make format`, review the diff, then `make verify` locally. No assets overwritten.

Proposed CHANGEPLAN additions (leave unchecked until acceptance):
- 8.5 Read-only inspection CLI (implemented previously).
- 8.6 Permanent native regression baseline and parameter semantics; verify units
  and applicability against Studio; retain unresolved semantics explicitly.
- 8.7 Semantic comparison and compact reporting, distinct from native grouping.
- 8.8 Final extraction validation, remaining resource/visibility/diagnostic cases
  and foundational documentation reconciliation.

Actual layer-hidden behavior, diagnostic severity, malformed resource validation,
complete mode-specific semantics and Studio unit verification remain open.
