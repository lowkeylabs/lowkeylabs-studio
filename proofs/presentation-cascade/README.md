# N5.1 — presentation cascade proof

From the repository root, run:

```sh
uv run --locked python proofs/presentation-cascade/probe.py
```

Requires Quarto, the existing lowkey_studies package and a Python Jupyter kernel. The proof creates a temporary website, including a real symbolic link, and compares native metadata shortcodes with an experimental Python resolver limited to the studio-presentation mapping. It checks three modes, nested width overrides, local resource selection and source immutability. No network media retrieval occurs. Video links are deliberately used instead of embeds. The project resource is synthetic metadata only, not a real XS file.

This is a feasibility experiment, not production code. It assumes the default document execution directory and index.qmd naming; assertions expose failures. It does not implement Quarto profiles, general metadata merging, or the existing custom title block. No production files are replaced. If successful, investigate native effective metadata access before promoting the experimental resolver.
