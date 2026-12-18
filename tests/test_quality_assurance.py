import pandas as pd, pytest
from conftest import SYNTH

def test_no_false_certification_claims():
    q = pd.read_csv(SYNTH / "seed_quality_scenarios.csv")
    assert not q["official_certification_claimed"].any()
    assert not q["fabricated_lab_result_flag"].any()

def test_no_fabricated_accredited_lab_germination():
    g = pd.read_csv(SYNTH / "germination_testing_scenarios.csv")
    assert not g["is_accredited_lab_result"].any()

@pytest.mark.parametrize("col,lo,hi", [("physical_purity_pct", 0, 100), ("moisture_pct", 0, 30)])
def test_quality_ranges(col, lo, hi):
    q = pd.read_csv(SYNTH / "seed_quality_scenarios.csv")
    assert ((q[col] >= lo) & (q[col] <= hi)).all()

@pytest.mark.parametrize("idx", range(1, 17))
def test_batch_id_traceability(idx):
    q = pd.read_csv(SYNTH / "seed_quality_scenarios.csv")
    assert str(q.iloc[idx - 1]["batch_id"]).startswith("LOT-")
