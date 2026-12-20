import pandas as pd

from bharatelectra.validation import validate_panel, validate_source_register


def panel():
    return pd.DataFrame({
        "election_id": ["E1"], "election_year": [2024], "election_type": ["Lok Sabha"],
        "state_or_ut": ["Assam"], "geography_id": ["PC-1"], "geography_name": ["Example"],
        "boundary_version": ["v1"], "registered_electors": [1000],
        "votes_polled": [700], "valid_votes": [690], "source_id": ["S1"],
    })

def test_valid_panel():
    assert validate_panel(panel()) == []

def test_duplicate_key_is_reported():
    codes = {i.code for i in validate_panel(pd.concat([panel(), panel()], ignore_index=True))}
    assert "duplicate_election_geography" in codes

def test_votes_cannot_exceed_electors():
    frame = panel()
    frame.loc[0, "votes_polled"] = 1001
    assert "votes_exceed_electors" in {i.code for i in validate_panel(frame)}

def test_source_url_and_date_validation():
    source = pd.DataFrame({"source_id": ["S1"], "publisher": ["P"], "title": ["T"],
        "url": ["not-a-url"], "accessed_on": ["yesterday"], "reference_period": ["2024"],
        "method": ["manual"], "limitations": ["partial"]})
    codes = {i.code for i in validate_source_register(source)}
    assert {"invalid_source_url", "invalid_access_date"}.issubset(codes)
