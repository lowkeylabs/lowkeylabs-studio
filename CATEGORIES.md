# Category inventory — N3.3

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

Interactive selection and creation remain later slices. No CLI changes here.
