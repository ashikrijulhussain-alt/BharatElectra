import numpy as np
import pandas as pd

from bharatelectra.metrics import derive_electoral_metrics


def test_metric_formulas_and_zero_denominators():
    frame = pd.DataFrame({"registered_electors": [1000, 0], "votes_polled": [600, 0],
        "valid_votes": [590, 0], "candidate_reported_spend_inr": [10000, 1000],
        "advertising_spend_inr": [2000, 100], "advertising_impressions": [50000, 0]})
    result = derive_electoral_metrics(frame)
    assert result.loc[0, "turnout_rate"] == 0.6
    assert result.loc[0, "valid_vote_rate"] == 590 / 600
    assert result.loc[0, "candidate_spend_per_elector_inr"] == 10
    assert result.loc[0, "advertising_cpm_inr"] == 40
    assert np.isnan(result.loc[1, "turnout_rate"])
    assert np.isnan(result.loc[1, "advertising_cpm_inr"])
    assert "turnout_rate" not in frame.columns
