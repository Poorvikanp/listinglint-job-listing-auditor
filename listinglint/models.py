from dataclasses import dataclass

COLUMNS = ("id", "title", "operator", "work_mode", "hours_per_week",
           "compensation", "deadline", "url", "source_type",
           "evidence_url", "retrieved_on", "verified_by")

MISSING = "missing_data"
INVALID = "invalid_value"
REVIEW = "possible_inconsistency"


@dataclass(frozen=True)
class Finding:
    rule: str
    category: str
    listing_ids: tuple
    message: str
