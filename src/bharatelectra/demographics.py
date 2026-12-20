"""Aggregate demographic validation; no inference about individual political behaviour."""
import pandas as pd

RELIGION_SHARE_COLUMNS = (
    "hindu_share", "muslim_share", "christian_share", "sikh_share",
    "buddhist_share", "jain_share", "other_religions_share", "religion_not_stated_share",
)


def validate_demographic_context(frame: pd.DataFrame) -> list[dict]:
    """Validate geographic/census keys and aggregate population shares."""
    if not isinstance(frame, pd.DataFrame):
        raise TypeError("frame must be a pandas DataFrame")
    issues: list[dict] = []
    for column in ("geography_id", "census_year"):
        if column not in frame.columns:
            issues.append({"severity": "error", "code": "missing_column", "field": column})
    if issues:
        return issues
    if frame["geography_id"].isna().any():
        issues.append({"severity": "error", "code": "missing_geography_id"})
    if frame.duplicated(["geography_id", "census_year"]).any():
        issues.append({"severity": "error", "code": "duplicate_geography_census_year"})
    years = pd.to_numeric(frame["census_year"], errors="coerce")
    if years.isna().any() or (years < 1900).any() or (years > 2100).any():
        issues.append({"severity": "error", "code": "invalid_census_year"})
    present = [c for c in RELIGION_SHARE_COLUMNS if c in frame.columns]
    if present:
        values = frame[present].apply(pd.to_numeric, errors="coerce")
        invalid = values.notna() & ((values < 0) | (values > 1))
        if invalid.any().any():
            issues.append({"severity": "error", "code": "share_out_of_range"})
        complete = values.notna().all(axis=1)
        totals = values.loc[complete].sum(axis=1)
        if ((totals < 0.97) | (totals > 1.03)).any():
            issues.append({"severity": "warning", "code": "shares_do_not_sum_to_one",
                "message": "Check category coverage, denominator and rounding."})
    return issues


def describe_religion_context(frame: pd.DataFrame) -> dict:
    """Summarise demographic-only data; does not join it to electoral outcomes."""
    errors = [i for i in validate_demographic_context(frame) if i["severity"] == "error"]
    if errors:
        raise ValueError(f"Demographic context has validation errors: {errors}")
    present = [c for c in RELIGION_SHARE_COLUMNS if c in frame.columns]
    result = {
        "geographic_units": int(frame["geography_id"].nunique()),
        "census_years": sorted(int(v) for v in
            pd.to_numeric(frame["census_year"], errors="coerce").dropna().unique()),
        "share_medians": {},
        "interpretation": "Aggregate descriptive context only; not individual voting behaviour.",
    }
    for column in present:
        values = pd.to_numeric(frame[column], errors="coerce").dropna()
        result["share_medians"][column] = None if values.empty else float(values.median())
    return result
