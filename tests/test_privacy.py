import re, pandas as pd, pytest
from conftest import SYNTH, DATASETS

EMAIL_RE = re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}")

def test_no_restricted_coordinates_stored():
    b = pd.read_csv(SYNTH / "biodiversity_genetic_resource_scenarios.csv")
    assert not b["restricted_coordinates_stored"].any()

@pytest.mark.parametrize("name,_", DATASETS[:19])
def test_no_emails_or_pii_columns(name, _):
    df = pd.read_csv(SYNTH / f"{name}.csv")
    bad_cols = {"nik", "ktp", "phone", "email", "address", "full_name", "passport"}
    assert bad_cols.isdisjoint({c.lower() for c in df.columns})
    assert not EMAIL_RE.search(df.head(10).to_csv())
