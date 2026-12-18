import pandas as pd, pytest
from conftest import SYNTH

def test_variety_fk_integrity():
    cats = set(pd.read_csv(SYNTH / "crop_categories.csv")["category_id"])
    vars_df = pd.read_csv(SYNTH / "variety_profiles.csv")
    assert set(vars_df["category_id"]).issubset(cats)

def test_no_universal_prescriptions():
    clm = pd.read_csv(SYNTH / "climate_resilient_matching_scenarios.csv")
    assert clm["universal_prescription_blocked"].all()

@pytest.mark.parametrize("idx", range(1, 14))
def test_variety_sample_fields(idx):
    vars_df = pd.read_csv(SYNTH / "variety_profiles.csv")
    row = vars_df.iloc[idx - 1]
    assert 50 <= row["maturity_days_est"] <= 180
    assert row["registration_status"] == "synthetic_unregistered_placeholder"
