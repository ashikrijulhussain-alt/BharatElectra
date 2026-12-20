"""Synthetic demonstration only. The values are not real election observations."""
import pandas as pd

from bharatelectra.demographics import describe_religion_context
from bharatelectra.metrics import derive_electoral_metrics
from bharatelectra.pipeline import summarize_panel
from bharatelectra.statistics import bootstrap_mean_interval, fit_association_ols

panel = pd.DataFrame({
    "election_id": ["DEMO-2024"] * 6, "election_year": [2024] * 6,
    "election_type": ["synthetic_demo"] * 6, "state_or_ut": ["Demo"] * 6,
    "geography_id": [f"D{i}" for i in range(1, 7)],
    "geography_name": [f"Demo unit {i}" for i in range(1, 7)],
    "boundary_version": ["synthetic-v1"] * 6,
    "registered_electors": [10000, 12000, 9000, 11000, 15000, 8000],
    "votes_polled": [6500, 7800, 5400, 7700, 9600, 5200],
    "valid_votes": [6400, 7650, 5300, 7550, 9400, 5100],
    "candidate_reported_spend_inr": [100000, 120000, 90000, 105000, 140000, 80000],
    "advertising_spend_inr": [20000, 25000, 18000, 22000, 30000, 15000],
    "advertising_impressions": [50000, 60000, 45000, 52000, 75000, 38000],
    "source_id": ["SYNTHETIC"] * 6,
    "literacy_rate": [0.72, 0.75, 0.68, 0.80, 0.83, 0.66],
    "urban_share": [0.2, 0.35, 0.1, 0.45, 0.6, 0.08],
})
derived = derive_electoral_metrics(panel)
print("SYNTHETIC DATA — NOT REAL ELECTION OBSERVATIONS")
print(derived[["geography_id", "turnout_rate", "candidate_spend_per_elector_inr",
    "advertising_spend_per_elector_inr", "advertising_cpm_inr"]].to_string(index=False))
print("\nValidation:", summarize_panel(panel)["validation"])
print("\nTurnout bootstrap interval:", bootstrap_mean_interval(derived["turnout_rate"], seed=7))
print("\nIllustrative operational association:")
print(fit_association_ols(derived, "turnout_rate",
    ["candidate_spend_per_elector_inr", "literacy_rate", "urban_share"]))

demographic_only = pd.DataFrame({
    "geography_id": ["D1", "D2"], "census_year": [2011, 2011],
    "hindu_share": [0.50, 0.60], "muslim_share": [0.30, 0.20],
    "christian_share": [0.05, 0.05], "sikh_share": [0.01, 0.01],
    "buddhist_share": [0.02, 0.02], "jain_share": [0.01, 0.01],
    "other_religions_share": [0.05, 0.05], "religion_not_stated_share": [0.06, 0.06],
})
print("\nAggregate demographic-only summary:", describe_religion_context(demographic_only))
