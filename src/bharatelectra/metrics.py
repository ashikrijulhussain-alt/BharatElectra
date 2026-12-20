"""Transparent derived measures. Amounts must share currency and scope."""
import numpy as np
import pandas as pd


def _safe_ratio(numerator: pd.Series, denominator: pd.Series) -> pd.Series:
    num = pd.to_numeric(numerator, errors="coerce")
    den = pd.to_numeric(denominator, errors="coerce")
    return num.div(den.where(den > 0)).replace([np.inf, -np.inf], np.nan)


def derive_electoral_metrics(frame: pd.DataFrame) -> pd.DataFrame:
    """Return a copy with turnout, valid-vote and disclosed-spend intensity measures.

    Missing or zero denominators yield NaN, never zero. The input is not mutated.
    """
    if not isinstance(frame, pd.DataFrame):
        raise TypeError("frame must be a pandas DataFrame")
    result = frame.copy()
    pairs = [
        ("votes_polled", "registered_electors", "turnout_rate", 1.0),
        ("valid_votes", "votes_polled", "valid_vote_rate", 1.0),
        ("candidate_reported_spend_inr", "registered_electors",
         "candidate_spend_per_elector_inr", 1.0),
        ("advertising_spend_inr", "registered_electors",
         "advertising_spend_per_elector_inr", 1.0),
        ("advertising_spend_inr", "advertising_impressions", "advertising_cpm_inr", 1000.0),
    ]
    for numerator, denominator, output, multiplier in pairs:
        if {numerator, denominator}.issubset(result.columns):
            result[output] = _safe_ratio(
                pd.to_numeric(result[numerator], errors="coerce") * multiplier,
                result[denominator],
            )
    return result
