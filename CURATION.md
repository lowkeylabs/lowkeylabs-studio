# Notebook curation

Curation relocates a complete entry directory without changing authored content. Groups are optional locations, not categories or document classes.

## CLI

```bash
lks
lks --entry notes/copper-pendant --move fabrications
lks --entry notes/copper-pendant --move fabrications --apply
lks --entry fabrications/copper-pendant --rename mopa-copper-pendant
lks --entry fabrications/copper-pendant --rename mopa-copper-pendant --apply
```

Use exact Notebook-relative directory paths, not numeric IDs or `index.qmd` filenames. `--move` selects an existing parent and retains the folder name; `--rename` selects a literal single folder name in the existing parent. Nested parents and `--move .` are supported. Quote names containing spaces. Select exactly one action; do not combine relocation with filters, categories, creation, merge, remove or legacy subcommands. `--repository-root` selects the repository containing `notebook/`.

Preview is read-only and reports `Folders moved: 0`. Append `--apply` to replan, report impacts, revalidate and relocate; success reports `Folders moved: 1`. Each invocation is independent; there is no stored preview or confirmation snapshot.

## Python APIs

```python
from pathlib import Path
from lowkey_studies.notebook import select_entry
from lowkey_studies.move_plan import plan_move, plan_rename, plan_relocation
from lowkey_studies.move_impact import inspect_move
from lowkey_studies.move_apply import apply_move

repository = Path('.')
notebook = repository / 'notebook'
entry = select_entry(notebook, Path('notes/copper-pendant'))
plan = plan_move(notebook, entry.path, Path('fabrications'))
impact = inspect_move(repository, plan)
# Review impact before explicitly calling apply_move(notebook, plan).
```

`plan_rename(root, selection, name)` renames within the current parent; `plan_relocation(root, selection, destination)` accepts a complete relative destination. `MovePlan` contains source and destination paths relative to the Notebook root. `apply_move` returns the destination relative to that root. The Python application API does not require an impact report; callers are responsible for review.

## Validation and preservation

The source must contain a regular `index.qmd` below the Notebook root. Absolute paths, parent traversal, symbolic-link path components, existing destinations (including dangling links), missing destination parents, no-op moves and moves into descendants are rejected. Rename names cannot be empty, dot, dot-dot or contain path separators. Native directory rename preserves the folder contents, including nested entries and assets; titles, categories and links are not rewritten. Internal symbolic links are moved without dereferencing and their targets may need review. Cross-filesystem moves fail rather than copying and deleting. No implicit directory creation, rendering, Git commit or publication.

## Impact report and limitations

`MoveImpact` contains `urls`, `references`, `metadata_before` and `metadata_after`. URLs assume conventional `index.qmd` to `index.html` rendering, including nested entries encountered by the scan. References are advisory incoming/outgoing hints with repository-relative path, line number and target. Common inline Markdown links/images and simple Quarto includes are recognized; colocated relative links that retain their meaning are not reported. The scan reads QMD and Markdown, excluding hidden directories, symbolic links and directories named `docs`, `local-projects`, `tests`, `src` or `assets`. Consequently entries under excluded directory names may be omitted from the report even though relocation moves them. Reference-style Markdown, HTML, YAML, absolute Studio URLs and dynamic listings are not comprehensively analyzed; code examples may produce false positives. Ancestor `_metadata.yml` and `_metadata.yaml` paths are reported for the selected folder, not effective Quarto configuration or a separate inheritance analysis for every nested entry. Review templates, assets and published links manually.

Application revalidates paths immediately before native rename. It assumes single-user operation without concurrent filesystem changes: a destination created between validation and rename may be overwritten if the operating system permits replacing an empty directory. Plans identify paths, not persistent identities or content fingerprints. No filesystem locking or atomic no-overwrite guarantee is provided. Avoid concurrent edits or moves.

After application, inspect `git status --short` and `git diff`, repair affected references explicitly, and render separately before authorized publication. Manual moves remain supported. Numeric selection, automatic redirects, automatic reference repair and batch moves are deferred.
