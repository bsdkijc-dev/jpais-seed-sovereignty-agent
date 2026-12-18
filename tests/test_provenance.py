import pandas as pd, pytest
from conftest import SYNTH, DATASETS

REQ = ["record_id", "data_origin", "synthetic_status", "source_reference",
       "verification_status", "created_at", "last_updated_at", "confidence_level", "limitations"]

@pytest.mark.parametrize("name,_", DATASETS)
def test_mandatory_provenance_columns(name, _):
    df = pd.read_csv(SYNTH / f"{name}.csv")
    for col in REQ:
        assert col in df.columns
        assert df[col].notna().all()
