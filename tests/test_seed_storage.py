import pandas as pd, pytest
from conftest import SYNTH

def test_storage_bounds():
    s = pd.read_csv(SYNTH / "seed_storage_inventory_scenarios.csv")
    assert ((s["target_moisture_pct"] > 0) & (s["target_moisture_pct"] < 20)).all()
    assert ((s["post_harvest_loss_pct"] >= 0) & (s["post_harvest_loss_pct"] <= 100)).all()

@pytest.mark.parametrize("idx", range(1, 15))
def test_emergency_reserve_positive(idx):
    s = pd.read_csv(SYNTH / "seed_storage_inventory_scenarios.csv")
    assert s.iloc[idx - 1]["emergency_reserve_pct"] >= 10.0
