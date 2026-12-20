"""Auditable CSV pipeline and machine-readable summary."""
from pathlib import Path
import json
import numpy as np
import pandas as pd
from .metrics import derive_electoral_metrics
from .validation import validate_panel


def load_panel(path: str | Path) -> pd.DataFrame:
    return pd.read_csv(path)


def summarize_panel(frame: pd.DataFrame) -> dict:
    issues = validate_panel(frame)
    derived = derive_electoral_metrics(frame)
    numeric = {}
    for column in derived.select_dtypes(include="number").columns:
        values = pd.to_numeric(derived[column], errors="coerce")
        values = values.replace([np.inf, -np.inf], np.nan).dropna()
        if not values.empty:
            numeric[column] = {"count": int(values.size), "mean": float(values.mean()),
                "median": float(values.median()), "minimum": float(values.min()),
                "maximum": float(values.max())}
    years = pd.to_numeric(frame.get("election_year", pd.Series(dtype=float)),
                          errors="coerce").dropna()
    return {
        "project": "BharatElectra", "rows": int(len(frame)),
        "distinct_elections": int(frame["election_id"].nunique())
            if "election_id" in frame.columns else 0,
        "distinct_geographies": int(frame["geography_id"].nunique())
            if "geography_id" in frame.columns else 0,
        "year_range": [int(years.min()), int(years.max())] if not years.empty else None,
        "validation": {"passed": not any(i.severity == "error" for i in issues),
            "issue_count": len(issues), "issues": [i.to_dict() for i in issues]},
        "numeric_summary": numeric,
        "limitations": ["Coverage and source quality require review.",
            "Derived rates are descriptive, not causal.",
            "No candidate, party or winner forecast is produced."],
    }


def write_json_report(report: dict, path: str | Path) -> None:
    destination = Path(path)
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(json.dumps(report, indent=2, ensure_ascii=False,
                                      allow_nan=False), encoding="utf-8")
