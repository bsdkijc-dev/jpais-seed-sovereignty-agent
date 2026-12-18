"""Core schema, provenance, and justice-safeguard validators."""
from __future__ import annotations
import pandas as pd

REQUIRED_META = [
    "record_id", "data_origin", "synthetic_status", "source_reference",
    "verification_status", "created_at", "last_updated_at",
    "confidence_level", "limitations",
]

def check_required_meta(df: pd.DataFrame) -> bool:
    return all(col in df.columns and df[col].notna().all() for col in REQUIRED_META)

def check_unique_ids(df: pd.DataFrame) -> bool:
    return bool(df["record_id"].is_unique)

def check_no_false_certification(df: pd.DataFrame) -> bool:
    if "official_certification_claimed" in df.columns:
        return not bool(df["official_certification_claimed"].any())
    return True
