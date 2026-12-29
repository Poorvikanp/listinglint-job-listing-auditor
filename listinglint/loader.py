import csv
from pathlib import Path

from .models import COLUMNS

MAX_BYTES = 2_000_000
SOURCE_TYPES = {"synthetic", "public"}


class InputError(Exception):
    """The input file cannot be checked safely."""


def load(path):
    path = Path(path)
    if not path.is_file():
        raise InputError(f"File not found: {path}")
    if path.stat().st_size > MAX_BYTES:
        raise InputError("File is larger than 2 MB")
    try:
        with path.open(encoding="utf-8-sig", newline="") as handle:
            reader = csv.DictReader(handle, strict=True)
            absent = [c for c in COLUMNS if c not in (reader.fieldnames or [])]
            if absent:
                raise InputError("Missing columns: " + ", ".join(absent))
            rows = []
            for row in reader:
                if None in row:
                    raise InputError(f"Line {reader.line_num}: too many cells")
                rows.append({k: (v or "").strip() for k, v in row.items()})
    except UnicodeDecodeError:
        raise InputError("Save the file as 'CSV UTF-8' and try again") from None
    except csv.Error as error:
        raise InputError(f"Malformed CSV: {error}") from None
    _validate(rows)
    return rows


def _validate(rows):
    if not rows:
        raise InputError("The file has no data rows")
    ids = [r["id"] for r in rows]
    if "" in ids or len(set(ids)) != len(ids):
        raise InputError("Every row needs a unique, non-empty id")
    types = {r["source_type"] for r in rows}
    if len(types) != 1 or not types <= SOURCE_TYPES:
        raise InputError("source_type must be all 'synthetic' or all 'public'")
    if types == {"public"}:
        for r in rows:
            if not r["evidence_url"].startswith("https://") or not r["retrieved_on"]:
                raise InputError(f"Row {r['id']}: public data needs an https "
                                 "evidence_url and retrieved_on")
