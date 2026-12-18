import pandas as pd, pytest
from conftest import SYNTH

def test_16_paid_youth_roles_present():
    e = pd.read_csv(SYNTH / "youth_seed_employment_profiles.csv")
    assert e["youth_role"].nunique() == 16
    assert e["is_paid_work"].all()
    assert not e["unpaid_volunteer_substitute"].any()

def test_positive_compensation():
    e = pd.read_csv(SYNTH / "youth_seed_employment_profiles.csv")
    assert (e["illustrative_monthly_pay_idr"] > 0).all()

@pytest.mark.parametrize("idx", range(1, 19))
def test_employment_enterprise_fk(idx):
    ents = set(pd.read_csv(SYNTH / "seed_enterprise_scenarios.csv")["enterprise_id"])
    emp = pd.read_csv(SYNTH / "youth_seed_employment_profiles.csv")
    assert emp.iloc[idx - 1]["enterprise_id"] in ents
