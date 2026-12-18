import pandas as pd, pytest
from conftest import SYNTH

def test_independent_diagnosis_blocked():
    b = pd.read_csv(SYNTH / "seed_health_biosecurity_scenarios.csv")
    assert b["independent_diagnosis_blocked"].all()
    assert b["authority_referral_required"].all()

@pytest.mark.parametrize("idx", range(1, 15))
def test_biosecurity_risk_category_valid(idx):
    b = pd.read_csv(SYNTH / "seed_health_biosecurity_scenarios.csv")
    assert b.iloc[idx - 1]["risk_category"] in {
        "seed_borne_fungi", "storage_insect", "counterfeit_mislabel",
        "quarantine_optk_check", "traceability_gap",
    }
