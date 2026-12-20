"""Schema and provenance checks for constituency-level election panels."""
from __future__ import annotations

from dataclasses import asdict, dataclass
from datetime import date
from urllib.parse import urlparse

import numpy as np
import pandas as pd

PANEL_REQUIRED = (
    "election_id", "election_year", "election_type", "state_or_ut",
    "geography_id", "geography_name", "boundary_version", "source_id",
)
SOURCE_REQUIRED = (
    "source_id", "publisher", "title", "url", "accessed_on",
    "reference_period", "method", "limitations",
)

@dataclass(frozen=True)
class ValidationIssue:
    severity: str
    code: str
    message: str
    row: int | None = None
    field: str | None = None

    def to_dict(self) -> dict:
        return asdict(self)


def validate_panel(frame: pd.DataFrame) -> list[ValidationIssue]:
    """Check panel keys and numeric counts without changing or imputing data."""
    if not isinstance(frame, pd.DataFrame):
        raise TypeError("frame must be a pandas DataFrame")
    issues: list[ValidationIssue] = []
    missing = [c for c in PANEL_REQUIRED if c not in frame.columns]
    for column in missing:
        issues.append(ValidationIssue("error", "missing_required_column",
                                      f"Required column is missing: {column}", field=column))
    if missing:
        return issues

    duplicates = frame.duplicated(["election_id", "geography_id"], keep=False)
    for idx in frame.index[duplicates]:
        issues.append(ValidationIssue("error", "duplicate_election_geography",
            "More than one row exists for the same election_id and geography_id.",
            row=int(idx) if isinstance(idx, (int, np.integer)) else None))

    years = pd.to_numeric(frame["election_year"], errors="coerce")
    invalid_year = years.isna() | (years < 1900) | (years > date.today().year + 2)
    for idx in frame.index[invalid_year]:
        issues.append(ValidationIssue("error", "invalid_election_year",
            "Election year is missing or outside the accepted range.",
            row=int(idx) if isinstance(idx, (int, np.integer)) else None,
            field="election_year"))

    labels = ("election_id", "election_type", "state_or_ut", "geography_id",
              "geography_name", "boundary_version", "source_id")
    for column in labels:
        invalid = frame[column].isna() | frame[column].astype(str).str.strip().eq("")
        for idx in frame.index[invalid]:
            issues.append(ValidationIssue("error", "blank_identifier_or_label",
                f"{column} must not be blank.",
                row=int(idx) if isinstance(idx, (int, np.integer)) else None, field=column))

    for column in ("registered_electors", "votes_polled", "valid_votes"):
        if column in frame.columns:
            values = pd.to_numeric(frame[column], errors="coerce")
            invalid = values.notna() & ((values < 0) | ~np.isfinite(values))
            for idx in frame.index[invalid]:
                issues.append(ValidationIssue("error", "invalid_nonnegative_count",
                    f"{column} must be finite and non-negative when supplied.",
                    row=int(idx) if isinstance(idx, (int, np.integer)) else None,
                    field=column))

    if {"registered_electors", "votes_polled"}.issubset(frame.columns):
        electors = pd.to_numeric(frame["registered_electors"], errors="coerce")
        polled = pd.to_numeric(frame["votes_polled"], errors="coerce")
        for idx in frame.index[electors.notna() & polled.notna() & (polled > electors)]:
            issues.append(ValidationIssue("error", "votes_exceed_electors",
                "votes_polled cannot exceed registered_electors.",
                row=int(idx) if isinstance(idx, (int, np.integer)) else None))

    if {"votes_polled", "valid_votes"}.issubset(frame.columns):
        polled = pd.to_numeric(frame["votes_polled"], errors="coerce")
        valid = pd.to_numeric(frame["valid_votes"], errors="coerce")
        for idx in frame.index[polled.notna() & valid.notna() & (valid > polled)]:
            issues.append(ValidationIssue("error", "valid_votes_exceed_polled",
                "valid_votes cannot exceed votes_polled.",
                row=int(idx) if isinstance(idx, (int, np.integer)) else None))
    return issues


def validate_source_register(frame: pd.DataFrame) -> list[ValidationIssue]:
    """Check minimum provenance fields for every imported source."""
    if not isinstance(frame, pd.DataFrame):
        raise TypeError("frame must be a pandas DataFrame")
    issues: list[ValidationIssue] = []
    missing = [c for c in SOURCE_REQUIRED if c not in frame.columns]
    for column in missing:
        issues.append(ValidationIssue("error", "missing_source_column",
            f"Required source field is missing: {column}", field=column))
    if missing:
        return issues
    for idx in frame.index[frame["source_id"].duplicated(keep=False)]:
        issues.append(ValidationIssue("error", "duplicate_source_id", "source_id must be unique.",
            row=int(idx) if isinstance(idx, (int, np.integer)) else None, field="source_id"))
    for idx, value in frame["url"].items():
        parsed = urlparse(str(value))
        if parsed.scheme not in {"http", "https"} or not parsed.netloc:
            issues.append(ValidationIssue("error", "invalid_source_url",
                "Source URL must be an absolute HTTP(S) URL.",
                row=int(idx) if isinstance(idx, (int, np.integer)) else None, field="url"))
    for idx, value in frame["accessed_on"].items():
        try:
            date.fromisoformat(str(value))
        except (TypeError, ValueError):
            issues.append(ValidationIssue("error", "invalid_access_date",
                "accessed_on must use YYYY-MM-DD.",
                row=int(idx) if isinstance(idx, (int, np.integer)) else None,
                field="accessed_on"))
    return issues
