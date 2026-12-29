import contextlib
import csv
import io
import tempfile
import unittest
from datetime import date
from pathlib import Path

from listinglint import rules
from listinglint.cli import main
from listinglint.loader import InputError, load
from listinglint.models import COLUMNS, INVALID, MISSING, REVIEW
from listinglint.report import write_reports

TODAY = date(2026, 12, 29)


def row(**changes):
    base = dict.fromkeys(COLUMNS, "")
    base.update(id="1", title="Web Design Intern", operator="Org",
                work_mode="Remote", hours_per_week="20", compensation="100",
                deadline="2027-01-31", url="https://example.com/1",
                source_type="synthetic")
    base.update(changes)
    return base


class MissingRule(unittest.TestCase):
    def test_reports_empty_fields(self):
        (finding,) = rules.check_missing([row(hours_per_week="", url="")], TODAY)
        self.assertEqual(finding.category, MISSING)
        self.assertEqual(finding.message, "Empty: hours_per_week, url")

    def test_complete_row_passes(self):
        self.assertEqual(rules.check_missing([row()], TODAY), [])


class DeadlineRule(unittest.TestCase):
    def categories(self, value):
        found = rules.check_deadline([row(deadline=value)], TODAY)
        return [f.category for f in found]

    def test_bad_format_and_impossible_date(self):
        self.assertEqual(self.categories("31/01/2027"), [INVALID])
        self.assertEqual(self.categories("2027-02-30"), [INVALID])

    def test_past_date_needs_review(self):
        self.assertEqual(self.categories("2026-12-28"), [REVIEW])

    def test_today_future_and_open_ended_pass(self):
        for value in ("2026-12-29", "2027-01-31", "Open until filled"):
            self.assertEqual(self.categories(value), [], value)


class DuplicateRule(unittest.TestCase):
    def test_same_title_and_url(self):
        rows = [row(), row(id="2", title="web  design intern",
                           url="https://example.com/1/")]
        found = rules.check_duplicates(rows, TODAY)
        self.assertEqual([f.listing_ids for f in found], [("1", "2")] * 2)

    def test_distinct_rows_pass(self):
        rows = [row(), row(id="2", title="QA Intern", url="https://example.com/2")]
        self.assertEqual(rules.check_duplicates(rows, TODAY), [])


class PayRule(unittest.TestCase):
    def check(self, title, pay):
        rows = [row(), row(id="2", title=title, compensation=pay)]
        return rules.check_pay_differences(rows, TODAY)

    def test_similar_title_different_pay(self):
        (finding,) = self.check("Web Design and Branding Intern", "Unpaid")
        self.assertEqual(finding.category, REVIEW)

    def test_same_pay_or_unrelated_title_passes(self):
        self.assertEqual(self.check("Web Design and Branding Intern", "100"), [])
        self.assertEqual(self.check("Web Security Intern", "Unpaid"), [])


class InputAndOutput(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.dir = Path(folder.name)

    def write(self, rows, columns=COLUMNS):
        path = self.dir / "in.csv"
        with path.open("w", encoding="utf-8", newline="") as handle:
            writer = csv.DictWriter(handle, columns, extrasaction="ignore")
            writer.writeheader()
            writer.writerows(rows)
        return path

    def test_rejects_unsafe_input(self):
        bad = [
            self.dir / "absent.csv",
        ]
        for path in bad:
            self.assertRaises(InputError, load, path)
        for rows in ([], [row(), row()],
                     [row(), row(id="2", source_type="public")],
                     [row(source_type="public")]):
            self.assertRaises(InputError, load, self.write(rows))
        self.assertRaises(InputError, load, self.write([row()], COLUMNS[:-1]))

    def test_formula_text_is_neutralised(self):
        rows = [row(title="=SUM(A1) Intern", hours_per_week="")]
        finding = rules.Finding("R", REVIEW, ("1",), "=HYPERLINK(1)")
        write_reports([finding], rows, TODAY, self.dir)
        text = (self.dir / "audit.csv").read_text(encoding="utf-8-sig")
        self.assertIn("'=HYPERLINK(1)", text)

    def test_cli_exit_codes(self):
        sink = io.StringIO()
        with contextlib.redirect_stdout(sink), contextlib.redirect_stderr(sink):
            good = main([str(self.write([row()])), "--out", str(self.dir / "r")])
            bad = main([str(self.dir / "absent.csv")])
        self.assertEqual((good, bad), (0, 2))
        self.assertTrue((self.dir / "r" / "audit.md").is_file())


if __name__ == "__main__":
    unittest.main()
