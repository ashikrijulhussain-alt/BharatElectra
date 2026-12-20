import pandas as pd
import pytest

from bharatelectra.statistics import (
    bootstrap_mean_interval,
    fit_association_ols,
    pearson_correlation,
)


def test_pearson_perfect_positive():
    assert pearson_correlation([1, 2, 3, 4], [2, 4, 6, 8])["r"] == pytest.approx(1)

def test_bootstrap_is_reproducible():
    assert bootstrap_mean_interval([1, 2, 3, 4], seed=5) == bootstrap_mean_interval([1, 2, 3, 4], seed=5)

def test_ols_turnout_association():
    frame = pd.DataFrame({"turnout_rate": [0.4, 0.5, 0.6, 0.7, 0.8],
                          "literacy_rate": [0.3, 0.4, 0.5, 0.6, 0.7]})
    result = fit_association_ols(frame, "turnout_rate", ["literacy_rate"])
    assert result["r_squared_in_sample"] == pytest.approx(1)

def test_ols_rejects_candidate_vote_share_target():
    with pytest.raises(ValueError):
        fit_association_ols(pd.DataFrame(), "candidate_vote_share", ["literacy_rate"])

def test_ols_rejects_religion_predictor():
    frame = pd.DataFrame({"turnout_rate": [0.4, 0.5, 0.6],
                          "muslim_share": [0.2, 0.3, 0.4]})
    with pytest.raises(ValueError):
        fit_association_ols(frame, "turnout_rate", ["muslim_share"])
