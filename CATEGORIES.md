# Category inventory and maintenance

`lowkey_studies.categories.list_categories(notebook_root, *expressions)` returns
an immutable tuple of `CategoryCount(name, count)` records. Optional expressions
use the existing Notebook query API and combine with AND. Without expressions,
all discovered entries participate.

Counts represent distinct entries, not occurrences. Category field names and
values are compared using Unicode casefolding. The first spelling encountered
in sorted entry-path order and authored list order is retained. Results are
sorted by casefolded name. A scalar string is accepted as one category; missing,
null, non-string and blank values are ignored. Nonblank strings retain their
original whitespace. Ambiguous case-equivalent category fields raise an error.
Only local front matter is used; no inherited Quarto metadata or registry.
No authored files are modified.

```python
from pathlib import Path
from lowkey_studies.categories import list_categories

for category in list_categories(Path("notebook")):
    print(category.name, category.count)
```

Interactive capture accepts category IDs or names and new names. Inventory is available through `lks --categories`, optionally with repeatable filters.

## Maintenance (N3.7)

```bash
lks --categories UV --rename "UV Laser"
lks --categories 'UV,"UV Laser"' --merge "UV Laser"
lks --categories Obsolete --remove
```

Append `--apply` to write. Source selections use CSV names, not IDs; rename requires one source. Matching uses casefolding. Affected categories are deduplicated at their first applicable position; unrelated duplicates and non-string values remain untouched. Removing the last category leaves an empty list. Missing matches are no-ops. Maintenance is Notebook-wide, without filters.

Python APIs: `category_edit.edit_categories(source, sources, target)` returns bytes; `category_preview.preview_categories(repository_root, sources, target)` returns changes and references; `category_apply.apply_categories(repository_root, plan)` returns the number written. None target means removal. Plan paths are repository-relative. Body bytes are preserved; YAML whitespace and quoting may change and removed item comments may be lost.

Reference hints use case-insensitive substring matching in authored QMD, YAML and EJS files, excluding generated output, hidden directories, tests, source, assets and local intake. They may include prose and category declarations; they are not exhaustive or confirmed dependencies. Review manually. Each CLI invocation replans. Application preflights original bytes and paths, then rechecks before each atomic per-document replacement. Temporary sibling files preserve permission bits and are cleaned up on ordinary failure. Batches are not transactional and may partially succeed. No fsync durability guarantee, filesystem locking, or preservation guarantee for ownership, ACLs, extended attributes or hard-link identity; abrupt termination may leave temporary files. Review Git diffs and render separately.
