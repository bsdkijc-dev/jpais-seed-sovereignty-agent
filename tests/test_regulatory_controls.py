import json, pandas as pd, pytest
from conftest import SYNTH, REF

def test_verified_official_urls_present():
    regs = json.loads((REF / "verified_regulatory_instruments.json").read_text())
    assert len(regs) == 6
    for r in regs:
        assert r["official_source_url"].startswith("https://")
        assert r["verification_date"] == "2026-12-18"

def test_no_assumed_exemptions():
    p = pd.read_csv(SYNTH / "regulatory_provisions.csv")
    assert not p["exemption_assumed"].any()

@pytest.mark.parametrize("idx", range(1, 19))
def test_provision_fk_to_instrument(idx):
    inst = set(pd.read_csv(SYNTH / "regulatory_instruments.csv")["record_id"])
    prv = pd.read_csv(SYNTH / "regulatory_provisions.csv")
    assert prv.iloc[idx - 1]["instrument_record_id"] in inst
