# ListingLint

A rule-based review aid for job listing data. Built by Poorvika for the Brotherhood Team Intern Challenge (AI Automation Intern).

ListingLint flags items for a person to check. It never labels a listing as fraudulent or wrong.

## Problem
The [opportunities page](https://www.brotherhood.team/opportunities) showed 31 published roles and says listings appear after a second-person review. In the copy read on 29 Dec 2026, some similarly named roles showed different pay terms. These may be intentional. ListingLint makes such pairs easy to find. It is an outside proposal, not a known internal problem.

## Features
| Rule | Flags |
|---|---|
| R1 | Empty required fields (`missing_data`) |
| R2 | Badly formatted dates (`invalid_value`) or past deadlines. "Open until filled" is accepted |
| R3 | Repeated titles or URLs |
| R4 | Similar titles with different pay text |

Reports are written as CSV and Markdown, with blank `human_decision` and `reviewer_note` columns. Python standard library only; no network calls, API keys or LLM.

## Architecture
`CSV -> loader (validate) -> rules (4 checks) -> report (CSV + Markdown)`, run by `cli`. See [docs/architecture.md](docs/architecture.md).

## Installation and execution (Windows PowerShell)
Needs Python 3.10 or newer. Nothing to install.

```powershell
cd listinglint
py -m unittest discover -v
py -m listinglint data\synthetic\listings.csv --as-of 2026-12-29 --out reports\synthetic
py -m listinglint data\public\listings.csv --as-of 2026-12-29 --out reports\public
```

Exit code 0 means the check ran (findings do not change it); 2 means the input could not be checked.

## Testing results
Run by the author on Windows with Python 3.13.5:

| Check | Result |
|---|---|
| Unit tests | 12 of 12 passed |
| Synthetic data | 8 listings, 6 findings |
| Public data | 31 listings, 6 possible inconsistencies |
| Reports | CSV and Markdown generated |

Passing tests show the code behaves as written on the tested cases. They do not show that the public findings are real problems.

## Sample output
```
Checked 31 public listings
  possible_inconsistency: 6
6 items for human review. Reports saved in: reports\public
WARNING: 31 public rows are not yet verified by a person
```
Example finding (R4): "Graphic Design Intern" (paid stipend) and "Graphic Design & Social Media Creatives Intern" (unpaid start).

## Data
- `data/synthetic/`: made-up rows for testing and demos.
- `data/public/`: public listings transcribed with AI assistance, pay wording shortened, **unverified**.

## More
[90-day plan](docs/90_day_plan.md) · [Limitations](docs/limitations.md) · [AI disclosure](docs/ai_disclosure.md)
