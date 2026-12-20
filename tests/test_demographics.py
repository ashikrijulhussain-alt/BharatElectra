import pandas as pd

from bharatelectra.demographics import describe_religion_context, validate_demographic_context


def test_aggregate_religion_shares():
    frame = pd.DataFrame({"geography_id": ["G1"], "census_year": [2011],
        "hindu_share": [0.50], "muslim_share": [0.30], "christian_share": [0.05],
        "sikh_share": [0.01], "buddhist_share": [0.02], "jain_share": [0.01],
        "other_religions_share": [0.05], "religion_not_stated_share": [0.06]})
    assert validate_demographic_context(frame) == []
    assert describe_religion_context(frame)["census_years"] == [2011]

def test_invalid_share():
    frame = pd.DataFrame({"geography_id": ["G1"], "census_year": [2011],
                          "muslim_share": [1.2]})
    codes = {i["code"] for i in validate_demographic_context(frame)}
    assert "share_out_of_range" in codes
