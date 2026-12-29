import argparse
import sys
from collections import Counter
from datetime import date

from .loader import InputError, load
from .report import write_reports
from .rules import run_all


def main(argv=None):
    parser = argparse.ArgumentParser(prog="listinglint")
    parser.add_argument("csv_file")
    parser.add_argument("--out", default="reports", help="output folder")
    parser.add_argument("--as-of", type=date.fromisoformat, default=date.today(),
                        help="YYYY-MM-DD, default today")
    args = parser.parse_args(argv)
    try:
        rows = load(args.csv_file)
        findings = run_all(rows, args.as_of)
        write_reports(findings, rows, args.as_of, args.out)
    except (InputError, OSError) as error:
        print(f"ERROR: {error}", file=sys.stderr)
        return 2
    print(f"Checked {len(rows)} {rows[0]['source_type']} listings")
    for category, count in sorted(Counter(f.category for f in findings).items()):
        print(f"  {category}: {count}")
    print(f"{len(findings)} items for human review. Reports saved in: {args.out}")
    unverified = sum(1 for r in rows if not r["verified_by"])
    if rows[0]["source_type"] == "public" and unverified:
        print(f"WARNING: {unverified} public rows are not yet verified by a person")
    return 0
