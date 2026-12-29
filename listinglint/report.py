import csv
from pathlib import Path

HEADER = ("rule", "category", "listing_ids", "details", "evidence",
          "human_decision", "reviewer_note")


def _records(findings, rows):
    by_id = {r["id"]: r for r in rows}
    for f in findings:
        links = dict.fromkeys(by_id[i]["evidence_url"] for i in f.listing_ids)
        links.update(dict.fromkeys(
            by_id[i]["url"] for i in f.listing_ids if by_id[i]["source_type"] == "public"))
        yield (f.rule, f.category, " ".join(f.listing_ids), f.message,
               " ".join(k for k in links if k), "", "")


def _safe_cell(value):
    """Stop spreadsheet apps from running cell text as a formula."""
    return "'" + value if value.startswith(("=", "+", "-", "@", "\t", "\r")) else value


def _md(value):
    for old, new in (("&", "&amp;"), ("<", "&lt;"), ("|", "\\|"),
                     ("[", "\\["), ("\n", " "), ("\r", " ")):
        value = value.replace(old, new)
    return value


def write_reports(findings, rows, as_of, out_dir):
    out = Path(out_dir)
    out.mkdir(parents=True, exist_ok=True)
    records = list(_records(findings, rows))
    with (out / "audit.csv").open("w", encoding="utf-8-sig", newline="") as handle:
        writer = csv.writer(handle)
        writer.writerow(HEADER)
        writer.writerows([_safe_cell(v) for v in rec] for rec in records)

    kind = rows[0]["source_type"]
    verified = sum(1 for r in rows if r["verified_by"])
    lines = ["# ListingLint audit", "",
             f"- Data type: **{kind.upper()}**",
             f"- Listings checked: {len(rows)}",
             f"- Rows verified by a person: {verified} of {len(rows)}",
             f"- Checked as of: {as_of}",
             f"- Items for review: {len(records)}", "",
             "A finding is a prompt for human review. It does not mean that a "
             "listing is wrong or fraudulent.", "",
             "| " + " | ".join(HEADER) + " |", "|" + "---|" * len(HEADER)]
    lines += ["| " + " | ".join(_md(v) for v in rec) + " |" for rec in records]
    (out / "audit.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
