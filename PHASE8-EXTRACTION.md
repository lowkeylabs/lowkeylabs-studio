# Phase 8.1–8.4 extraction candidate

Base: lowkeylabs/studies 52131364126e45354e5ecda56cf949cb515717cf.
Read-only Python API: `lowkey_xs.extract_project(path)`.
Archive access is centralized; identity reading does not require a format marker.
Native records are retained in typed containers, including group/sticker records,
material names, mode data and resolved settings. Applicable settings filtering is
conservative and incomplete. Configuration grouping uses full resolved values,
not just power and speed. No CLI or YAML synchronization is included.

Reference: https://github.com/bartwaw/XS_to_LBRN/tree/d58c84004e970402fae09f1ed1eccd058d2441f3
(MIT, copyright 2026 bartwaw). Independent implementation informed by its archive,
chunk, component and ordered patch handling; no wholesale source vendoring.

Run `make verify` and `make coverage` in the repository. For optional local native
fixtures set LKS_XS_FIXTURES to a directory containing all five original filenames
(Baird-calavera.xs, Ornament By.xs, Provenance.xs, Baird-cat-coaster.xs,
test-x1-multi.xs). Without this variable the three committed fixtures are used
and the two X1 tests skip. No customer binaries are included in this delivery.

Verification here: eleven tests passed with Python 3.13.5 and all five native
fixtures. Locked Python 3.14, full regression suite, Ruff and Pyright not verified.

Remaining acceptance work: validate resource reference integrity and vector
hashes, formalize sticker relationship validation, verify component handling and
exclusions with native examples, validate unsupported schema/mode variants,
check material overrides and unknown units, and expand negative tests. The
active device is used for all canvases; multi-device association is not supported.
Raw records are mutable despite frozen outer dataclasses. Archive size limits
(128 MiB member, 512 MiB total) are provisional. Phase 8 remains unchecked.

## Package migration

This ZIP supersedes the original Phase 8 ZIP. If already applied, remove the six
old `src/lowkey_studies/xs_*.py` files and the two old `tests/test_xs_*.py` files
after reviewing local changes. Keep `project_identity.py` as a compatibility shim.
Both packages are included in the same wheel and coverage target. No new dependency.
The refactor preserves extraction semantics; remaining acceptance work is unchanged.
