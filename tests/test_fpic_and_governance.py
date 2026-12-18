import json, pandas as pd, pytest
from conftest import SYNTH, ROOT

def test_seed_bank_governance_fields():
    csb = pd.read_csv(SYNTH / "community_seed_bank_profiles.csv")
    for col in ["fpic_status", "benefit_sharing_status", "grievance_mechanism_status", "legal_verification_status"]:
        assert col in csb.columns and csb[col].notna().all()

def test_knowledge_graph_export_integrity():
    kg = json.loads((ROOT / "data" / "processed" / "knowledge_graph_schema.json").read_text())
    assert "GrievanceChannel" in kg["nodes"]
    assert "BenefitSharingAgreement" in kg["nodes"]
    assert "HAS_GRIEVANCE_CHANNEL" in kg["relationships"]
    assert "HAS_BENEFIT_SHARING" in kg["relationships"]
    assert "HAS_FPIC_STATUS" in kg["relationships"]

@pytest.mark.parametrize("idx", range(1, 21))
def test_community_fpic_and_redress_populated(idx):
    comms = pd.read_csv(SYNTH / "rural_communities.csv")
    row = comms.iloc[(idx - 1) % len(comms)]
    assert pd.notna(row["fpic_status"])
    assert pd.notna(row["grievance_mechanism_status"])
