# N5.6.1 — Interactive Notebook metadata repair

Baseline: HEAD 36421c3a6f807fb490ef6308ddf0a5c66999b607
(`N5.5: Implement Notebook metadata normalization`; 768 accepted tests).

This is one independently testable slice. Policy-aware creation is **N5.6.2**,
not included in this archive. No repository files were modified remotely.

## Install

From the repository root:

1. Extract the archive, preserving its paths.
2. `git apply --check cli-repair.patch`
3. `git apply cli-repair.patch`
4. `rm cli-repair.patch` (and optionally this README after review).

The patch only adds `--repair` dispatch to the current CLI. The new modules
are complete source files. Your existing source and tests remain untouched.

## Verify

```
uv run --locked ruff check .
uv run --locked pyright
uv run --locked pytest
```

This archive adds 12 pytest cases (10 pure/parameterized and 2 CLI), so the
expected count from the accepted 768-test baseline is **780**, assuming no
other changes. Full-suite, Ruff, and Pyright acceptance must be run locally.

## Use

```
lks --entry studies/uv --repair
lks --entry studies/uv --repair --apply
lks --filter 'categories=Creation' --repair
lks 1-5 --repair
```

The command asks about incomplete/invalid supported fields. Enter skips a
finding. A diff is displayed in both modes. **Without `--apply`, no files
change.** `--apply` is the explicit authorization to write the entered
answers; it does not bypass validation.

## Boundaries

- Existing dates are never inferred; date entry requires a real YYYY-MM-DD.
- Missing local images must exist within the entry, or supply an HTTP(S) URL.
- Existing content, comments where round-trip permits, resource IDs, unknown
  metadata and QMD body are preserved by the shared frontmatter editor.
- Resource ID/record errors and missing named before/after images are reported
  for manual use of existing resource acquisition; they are not guessed.
- Apply reuses N5.5's per-document atomic replacement and stale-file preflight.
  No all-or-nothing transaction is promised for multiple documents.
- Existing audit findings may remain after skipped answers. Re-run `--audit`.
- CLI integration is a small targeted patch because a full replacement of
  `cli.py` would unnecessarily overwrite unrelated local work.
