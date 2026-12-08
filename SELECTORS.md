# Metadata selectors — N3.2.1

The independent `lowkey_studies.selectors` module exposes `compile_selector(expression)` and a compiled selector with `matches(metadata)`. It requires no CLI, filesystem or Quarto dependency. The mapping is not modified.

| Predicate | Meaning |
| --- | --- |
| `tools=UV,MOPA` | All values present |
| `tools!=UV,MOPA` | Neither value present |
| `tools in (UV,MOPA)` | Any value present |
| `tools notin (UV,MOPA)` | No value present |
| `tools allin (UV,MOPA)` | All values present |
| `tools` | Key exists, even if null |
| `!tools` | Key absent |

Field names, keywords and values use Unicode casefolding. Matching is exact, not substring matching. Ambiguous case-equivalent keys for the requested field raise ValueError. Strings, booleans, integers, floats and dates use textual representations; null and nested collections are not matching scalar values. YAML lists match their supported scalar members. Missing keys match exclusion but not inclusion.

Whitespace is required around set keywords and prohibited around symbolic operators, commas and inside set parentheses except inside quoted values. Single or double quotes delimit literals; escape the matching quote or backslash with a backslash. Empty quoted strings are allowed. Syntax errors include a column and caret. Leading and trailing whitespace are rejected.

```python
from lowkey_studies.selectors import compile_selector

selector = compile_selector('tools="UV Laser",MOPA')
assert selector.matches({"tools": ["UV Laser", "MOPA"]})
```

N3.2.2 will add Boolean composition and grouping. N3.2.3 will integrate Notebook queries and CLI options. This slice does not change the CLI or native Quarto listings. Local full verification is pending; do not mark N3.2 complete yet.
