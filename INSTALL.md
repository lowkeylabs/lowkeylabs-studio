# Purpose revision

Based on main at `3bfaf090e868489a31bd7641c46b4a09325df919`.

Extract into the repository root. Review `purpose-revision.patch`, then run:

```sh
git apply --check --unidiff-zero purpose-revision.patch
git apply --unidiff-zero purpose-revision.patch
git diff -- README.md ARCHITECTURE.md DEFINITIONS.md PROMPTS.md CHANGEPLAN.md
```

The alternative `python3 apply-purpose-revision.py` checks every exact text anchor before writing; use it instead of the patch, not in addition. The SVG is already at its intended relative path. Commit the five Markdown documents and `assets/studies-purpose.svg` only; remove the installation helpers afterward. No code, native project, or generated website changes are included.

Patch syntax was tested on an exact-context fixture, not a complete checkout. Review the diff and preview the README figure before committing.
