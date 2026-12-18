import pandas as pd, pytest
from conftest import SYNTH, DATASETS

@pytest.mark.parametrize("name,_", DATASETS)
def test_synthetic_separation(name, _):
    df = pd.read_csv(SYNTH / f"{name}.csv")
    if name == "regulatory_instruments":
        assert set(df["data_origin"].unique()) == {"verified_official", "synthetic"}
        assert (df["data_origin"] == "verified_official").sum() == 6
    else:
        assert set(df["data_origin"].unique()) == {"synthetic"}
