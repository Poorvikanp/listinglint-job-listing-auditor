import re
from collections import defaultdict
from datetime import date
from itertools import combinations

from .models import INVALID, MISSING, REVIEW, Finding

REQUIRED = ("title", "operator", "work_mode", "hours_per_week",
            "compensation", "deadline", "url")
OPEN_ENDED = "open until filled"
STOPWORDS = {"intern", "and", "specialist"}
OVERLAP_THRESHOLD = 0.8


def _normalise(text):
    return " ".join(text.lower().split())


def check_missing(rows, as_of):
    found = []
    for r in rows:
        empty = [f for f in REQUIRED if not r[f]]
        if empty:
            found.append(Finding("R1 missing field", MISSING, (r["id"],),
                                 "Empty: " + ", ".join(empty)))
    return found


def check_deadline(rows, as_of):
    found = []
    for r in rows:
        value = r["deadline"]
        if not value or value.lower() == OPEN_ENDED:
            continue
        try:
            deadline = date.fromisoformat(value)
        except ValueError:
            found.append(Finding("R2 deadline", INVALID, (r["id"],),
                                 f"Not a YYYY-MM-DD date: {value}"))
            continue
        if deadline < as_of:
            found.append(Finding("R2 deadline", REVIEW, (r["id"],),
                                 f"Deadline {value} is before {as_of}"))
    return found


def check_duplicates(rows, as_of):
    found = []
    for field in ("title", "url"):
        groups = defaultdict(list)
        for r in rows:
            if r[field]:
                key = _normalise(r[field]) if field == "title" else r[field].rstrip("/")
                groups[key].append(r["id"])
        for key, ids in groups.items():
            if len(ids) > 1:
                found.append(Finding("R3 duplicate", REVIEW, tuple(ids),
                                     f"Same {field}: {key}"))
    return found


def _tokens(title):
    return set(re.findall(r"[a-z0-9]+", title.lower())) - STOPWORDS


def check_pay_differences(rows, as_of):
    found = []
    for a, b in combinations(rows, 2):
        ta, tb = _tokens(a["title"]), _tokens(b["title"])
        smaller = min(len(ta), len(tb))
        if smaller < 2 or len(ta & tb) / smaller < OVERLAP_THRESHOLD:
            continue
        pay_a, pay_b = a["compensation"], b["compensation"]
        if pay_a and pay_b and _normalise(pay_a) != _normalise(pay_b):
            found.append(Finding(
                "R4 similar title, different pay", REVIEW, (a["id"], b["id"]),
                f"'{a['title']}' ({pay_a}) vs '{b['title']}' ({pay_b})"))
    return found


RULES = (check_missing, check_deadline, check_duplicates, check_pay_differences)


def run_all(rows, as_of):
    return [finding for rule in RULES for finding in rule(rows, as_of)]
