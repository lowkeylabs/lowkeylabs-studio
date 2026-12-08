# Notebook curation

Curation relocates a complete entry directory without changing authored content. Groups are optional locations, not categories or document classes.

## CLI

```bash
lks
lks 2,4-7
lks 2,4-7 --move products
lks 2,4-7 --move products --apply
lks --filter categories=UV --move products/ornaments
lks --filter categories=UV --move products/ornaments --apply
lks --entry notes/copper-pendant --move fabrications
lks 3 --rename mopa-copper-pendant
```

Use exactly one selection mechanism: numeric IDs, one exact Notebook-relative directory path (`--entry`), or repeatable metadata filters for moves. Rename requires one numeric entry or explicit path, not filters. Numeric syntax uses positive decimal IDs, comma-separated lists and inclusive ascending ranges, without whitespace or leading zeros. Duplicate IDs are deduplicated. `--move` retains folder names and accepts missing or nested parents; `--move .` targets the Notebook root. `--rename` changes one folder name within its existing parent. Quote names containing spaces. Do not combine relocation with categories, creation, merge, remove or legacy subcommands. `--repository-root` selects the repository containing `notebook/`.

Preview reports planned directories, moves, skipped entries and advisory impacts without writes. Append `--apply` to replan and execute. Each invocation is independent; filters may match different entries at application time. There is no stored preview or confirmation snapshot.

## Numeric selection and cache

Full and filtered entry listings save ordered paths to `.lks-listing.json` at the repository root, excluded from Git. Empty listings replace the cache too. Numeric inspection preserves original IDs and does not replace the cache. Category inventory, capture and relocation preview preserve it. Nonempty move or rename application clears it before filesystem writes, even if application subsequently fails. Empty or entirely skipped moves preserve it. Rejected plans preserve it. Refresh with `lks` after application. Missing cache, invalid IDs or stale selected paths are errors. Unselected stale paths are not checked, and replacement at the same path cannot be detected. The cache is shared across terminals; another listing can retarget IDs. Avoid concurrent sessions and use canonical paths when necessary.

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

## Batch Python APIs

```python
from pathlib import Path
from lowkey_studies.batch_move_plan import plan_batch_move
from lowkey_studies.move_impact import inspect_batch_move
from lowkey_studies.batch_move_apply import apply_batch_move

repository = Path('.')
notebook = repository / 'notebook'
plan = plan_batch_move(notebook, (Path('notes/a'), Path('examples/b')), Path('products'))
impact = inspect_batch_move(repository, plan)
# Review impact before explicitly calling apply_batch_move(notebook, plan).
```

`BatchMovePlan` records `parent`, `moves`, `skipped` and `directories`. `BatchMoveImpact` reports URLs, references, per-move metadata ancestors and directories. `BatchMoveResult` records `completed`, `skipped` and `directories`. `BatchMoveError` exposes `result` and `pending` when a write fails. `create_destination` is a separate explicit directory-only API; normal batch application creates directories itself and revalidates the original plan. If using the directory-only API, replan before applying. Single-entry Python APIs above retain their existing-parent requirement.

## Validation and preservation

The source must contain a regular `index.qmd` below the Notebook root. Absolute paths, parent traversal, symbolic-link path components, existing destinations (including dangling links), and moves into descendants are rejected. Single-entry planning rejects missing destination parents and no-op moves; batch planning records missing parents and skips entries already at destination. Duplicate target names (including skipped entries) and overlapping selected folders reject the entire batch. Empty selections create no directories. Rename names cannot be empty, dot, dot-dot or contain path separators. Native directory rename preserves the folder contents, including nested entries and assets; titles, categories and links are not rewritten. Internal symbolic links are moved without dereferencing and their targets may need review. Cross-filesystem moves fail rather than copying and deleting. Batch application creates only planned directories, not templates, metadata or landing pages. No rendering, Git commit or publication.

## Impact report and limitations

`MoveImpact` contains `urls`, `references`, `metadata_before` and `metadata_after`. URLs assume conventional `index.qmd` to `index.html` rendering, including nested entries encountered by the scan. References are advisory incoming/outgoing hints with repository-relative path, line number and target. Common inline Markdown links/images and simple Quarto includes are recognized; colocated relative links that retain their meaning are not reported. The scan reads QMD and Markdown, excluding hidden directories, symbolic links and directories named `docs`, `local-projects`, `tests`, `src` or `assets`. Consequently entries under excluded directory names may be omitted from the report even though relocation moves them. Reference-style Markdown, HTML, YAML, absolute Studio URLs and dynamic listings are not comprehensively analyzed; code examples may produce false positives. Ancestor `_metadata.yml` and `_metadata.yaml` paths are reported for the selected folder, not effective Quarto configuration or a separate inheritance analysis for every nested entry. Review templates, assets and published links manually.

Batch impact analysis evaluates references against the complete relocation mapping, avoiding warnings for relative links that remain valid between moving entries. Application revalidates the full plan before writes and each move before native rename. Batches stop at the first failure; completed moves and created directories remain, with no automatic rollback. The CLI reports completed and pending moves and returns an error. Refresh the listing, inspect actual locations and replan remaining work. It assumes single-user operation without concurrent filesystem changes: a destination created between validation and rename may be overwritten if the operating system permits replacing an empty directory. Plans identify paths, not persistent identities or content fingerprints. No filesystem locking or atomic no-overwrite guarantee is provided. Avoid concurrent edits or moves.

After application, inspect `git status --short` and `git diff`, repair affected references explicitly, and render separately before authorized publication. Manual moves remain supported. Automatic redirects and automatic reference repair remain deferred.
