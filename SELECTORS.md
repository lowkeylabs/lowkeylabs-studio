# Metadata selectors — N3.2.2a

The independent `lowkey_studies.selectors` module exposes `compile_selector(expression)` and a compiled selector with `matches(metadata)`. It requires no CLI, filesystem or Quarto dependency. The mapping is not modified.

| Predicate | Meaning |
| --- | --- |
| `tools=UV,MOPA` | All values present |
| `tools!=UV,MOPA` | Neither value present |
| `tools in (UV,MOPA)` | Any value present |
| `tools notin (UV,MOPA)` | No value present |
| `tools allin (UV,MOPA)` | All values present |
| `title contains (air,brush)` | Any substring present |
| `title containsall (air,brush)` | All substrings present |
| `title notcontains (air,brush)` | No substring present |
| `tools` | Key exists, even if null |
| `!tools` | Key absent |

Field names, keywords and values use Unicode casefolding. Equality and set membership are exact; substring operators are explicit. Ambiguous case-equivalent keys for the requested field raise ValueError. Strings, booleans, integers, floats and dates use textual representations; null and nested collections are not matching scalar values. YAML lists match their supported scalar members. Missing keys match exclusion but not inclusion.

Whitespace is required around set keywords and prohibited around symbolic operators, commas and inside set parentheses except inside quoted values. Single or double quotes delimit literals; escape the matching quote or backslash with a backslash. Empty quoted strings are allowed except for substring operators. Syntax errors include a column and caret. Leading and trailing whitespace are rejected.

```python
from lowkey_studies.selectors import compile_selector

selector = compile_selector('tools="UV Laser",MOPA')
assert selector.matches({"tools": ["UV Laser", "MOPA"]})
```

## Substring matching

Substring operators compare Unicode-casefolded strings and string-valued list
members only. Each requested substring may match a different list member.
Numbers, booleans, dates, null and nested collections are ignored. Missing or
nontext fields match `notcontains` but not `contains` or `containsall`.
Empty substrings are syntax errors, including in skipped Boolean branches.
The same strict set whitespace and quoting rules apply.

## Boolean composition

Precedence is `not`, then `and`, then `or`. Parentheses override precedence.
Keywords are case-insensitive and require whitespace between operands; `not`
requires following whitespace. Whitespace immediately inside Boolean grouping
parentheses is optional, unlike set parentheses. `and`, `or`, and `not` are
reserved field names but remain valid predicate values. Evaluation short-circuits
from left to right; ambiguous keys in unevaluated branches do not raise errors.
The entire expression is parsed before evaluation, including skipped branches.

```python
selector = compile_selector(
    "(tools=UV or tools=MOPA) and not categories=Equipment"
)
assert selector.matches({"tools": ["UV"]})
```

The public return interface is `CompiledSelector`, with `matches(metadata)`.
Single predicates still use the existing immutable `Selector` implementation.
N3.2.1 was verified locally by the user (184 repository tests, Ruff and Pyright).
N3.2.3 will integrate Notebook queries and CLI options. This slice does not
change the CLI or native Quarto listings. N3.2.2 was verified locally by the user (215 repository tests, Ruff and Pyright).
Full local verification of N3.2.2a is pending; do not mark N3.2 complete yet.

## Notebook integration (N3.2.3)

`query_entries(notebook_root, *expressions)` returns entries in catalog order. No expressions returns the complete catalog. All expressions are compiled before discovery; multiple expressions combine with AND. The derived `group` replaces case-equivalent authored group keys in an evaluation-only copy. Other fields are local authored metadata. `lks --filter` is repeatable and cannot be combined with maintenance subcommands. Local integration verification pending.
