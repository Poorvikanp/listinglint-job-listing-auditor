# Architecture

```
listings.csv -> loader.py -> rules.py -> report.py -> audit.csv, audit.md
                        cli.py runs the three steps
```

| Module | Responsibility |
|---|---|
| `__init__.py` | Marks the package |
| `__main__.py` | Enables `py -m listinglint` and passes on the exit code |
| `cli.py` | Reads arguments, runs the steps, prints counts and the unverified-data warning, handles input and file errors |
| `models.py` | Column names, finding categories and the immutable `Finding` record |
| `loader.py` | Checks file size, encoding, columns, unique ids, one data type per file, and evidence fields for public rows |
| `rules.py` | Four independent functions taking `(rows, as_of)` and returning findings |
| `report.py` | Adds evidence links, neutralises spreadsheet formulas in CSV, escapes Markdown table text |

## Design choices
- **Rules, not an LLM:** each flag can be traced to a few lines of code and is repeatable.
- **`--as-of` date:** deadline results can be reproduced later.
- **Human decision columns:** the tool never changes a listing.
- **R4 matching:** title words, minus "intern", "and" and "specialist". A pair is compared when the shorter title has at least two words and at least 80% of them appear in the other.

To add a rule, write one function and add it to `RULES`.
