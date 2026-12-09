# N4.10.1 — isolated resource metadata proof

Run from repository root in WSL:

```bash
uv run --locked python -c 'import ipykernel, lowkey_studies; print("ready")'
uv run --locked python proofs/resource-metadata/probe.py
```

If ipykernel is absent, use an ephemeral uv dependency without changing the
project lockfile:

```bash
uv run --locked --with ipykernel python proofs/resource-metadata/probe.py
```

Requires Quarto on PATH and a functioning Python/Jupyter execution environment.
The script renders two separate temporary website projects, one per candidate
metadata key. It checks actual numeric and named lookup (including a gap in IDs),
Python-generated Markdown, local image, native download and video output,
byte-identical published assets and unchanged source bytes. The synthetic XS
fixture is deliberately not a valid machine project; only file transport is tested.
No Notebook content or generated site is modified. Temporary output is removed.

Record Quarto/Python versions and both results. Prefer `resources` only if it
passes without warnings or conflicts; otherwise prefer `studio-resources` if it
passes. If both fail, inspect render diagnostics before changing the contract.
The HTML checks intentionally require local video markup and unchanged files;
if the installed Quarto emits different valid markup, inspect and refine the proof.
This tests document-local execution in an isolated website, not shared includes.
Do not mark N4.10.1 complete until actual render results have been reviewed.
