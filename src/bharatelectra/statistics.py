"""Statistical utilities for bounded retrospective association research."""
import numpy as np
import pandas as pd

ALLOWED_TARGETS = {"turnout_rate", "valid_vote_rate"}
ALLOWED_PREDICTORS = {
    "candidate_spend_per_elector_inr", "advertising_spend_per_elector_inr",
    "advertising_cpm_inr", "advertising_count", "advertising_impressions",
    "literacy_rate", "urban_share", "population_density", "median_age",
    "unemployment_rate", "female_elector_share", "internet_access_share",
}


def pearson_correlation(x, y) -> dict:
    """Pearson's r using pairwise finite observations."""
    a = np.asarray(x, dtype=float).reshape(-1)
    b = np.asarray(y, dtype=float).reshape(-1)
    if a.size != b.size:
        raise ValueError("x and y must have the same number of observations")
    mask = np.isfinite(a) & np.isfinite(b)
    a, b = a[mask], b[mask]
    if a.size < 3:
        raise ValueError("At least three complete pairs are required")
    if np.std(a) == 0 or np.std(b) == 0:
        return {"n": int(a.size), "r": None,
                "note": "Correlation undefined for a constant variable."}
    return {"n": int(a.size), "r": float(np.corrcoef(a, b)[0, 1]),
            "note": "Association only; not a causal estimate."}


def bootstrap_mean_interval(values, confidence=0.95, n_resamples=5000, seed=42) -> dict:
    """Percentile bootstrap interval for a mean; assumes IID observations."""
    data = np.asarray(values, dtype=float).reshape(-1)
    data = data[np.isfinite(data)]
    if data.size < 2:
        raise ValueError("At least two finite observations are required")
    if not 0 < confidence < 1:
        raise ValueError("confidence must be strictly between 0 and 1")
    if n_resamples < 100:
        raise ValueError("n_resamples must be at least 100")
    rng = np.random.default_rng(seed)
    indices = rng.integers(0, data.size, size=(n_resamples, data.size))
    means = data[indices].mean(axis=1)
    alpha = (1.0 - confidence) / 2.0
    low, high = np.quantile(means, [alpha, 1.0 - alpha])
    return {"n": int(data.size), "mean": float(data.mean()),
            "confidence": float(confidence), "lower": float(low), "upper": float(high),
            "method": "percentile bootstrap",
            "assumption": "Independent and identically distributed observations."}


def fit_association_ols(frame: pd.DataFrame, target: str, predictors: list[str]) -> dict:
    """Fit in-sample OLS for turnout/valid-vote rates only.

    This is retrospective association, not causal inference or a forward election forecast.
    Religion-share fields and candidate/party vote-share targets are deliberately excluded.
    """
    if target not in ALLOWED_TARGETS:
        raise ValueError(f"target must be one of {sorted(ALLOWED_TARGETS)}")
    if not predictors:
        raise ValueError("At least one predictor is required")
    forbidden = sorted(set(predictors) - ALLOWED_PREDICTORS)
    if forbidden:
        raise ValueError(f"Unsupported or restricted predictors: {forbidden}")
    if len(set(predictors)) != len(predictors):
        raise ValueError("predictors must not contain duplicates")
    missing = [c for c in [target, *predictors] if c not in frame.columns]
    if missing:
        raise ValueError(f"Missing columns: {missing}")
    data = frame[[target, *predictors]].apply(pd.to_numeric, errors="coerce")
    data = data.replace([np.inf, -np.inf], np.nan).dropna()
    n, p = data.shape[0], len(predictors)
    if n < p + 2:
        raise ValueError(f"Need at least {p + 2} complete rows; found {n}")
    y = data[target].to_numpy(dtype=float)
    raw_x = data[predictors].to_numpy(dtype=float)
    scales = raw_x.std(axis=0, ddof=0)
    if np.any(scales == 0):
        constant = [predictors[i] for i, value in enumerate(scales) if value == 0]
        raise ValueError(f"Constant predictors cannot be fitted: {constant}")
    x = (raw_x - raw_x.mean(axis=0)) / scales
    design = np.column_stack([np.ones(n), x])
    beta, _, rank, _ = np.linalg.lstsq(design, y, rcond=None)
    fitted = design @ beta
    rss = float(np.sum((y - fitted) ** 2))
    tss = float(np.sum((y - y.mean()) ** 2))
    return {
        "n": int(n), "target": target,
        "standardised_coefficients": {
            name: float(beta[i + 1]) for i, name in enumerate(predictors)},
        "intercept": float(beta[0]),
        "r_squared_in_sample": None if tss == 0 else float(1 - rss / tss),
        "design_matrix_rank": int(rank),
        "interpretation": "Retrospective association only; not causal, individual-level or predictive.",
    }
