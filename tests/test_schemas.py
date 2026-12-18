import pandas as pd, pytest
from conftest import SYNTH, DATASETS

@pytest.mark.parametrize("name,expected", DATASETS)
def test_dataset_exists_and_row_count(name, expected):
    df = pd.read_csv(SYNTH / f"{name}.csv")
    assert len(df) == expected
    assert df["record_id"].is_unique

def test_total_record_count_6512():
    total = sum(len(pd.read_csv(SYNTH / f"{n}.csv")) for n, _ in DATASETS)
    assert total == 6512
