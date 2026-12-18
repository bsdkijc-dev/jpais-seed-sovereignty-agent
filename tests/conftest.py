from pathlib import Path
import json
import pandas as pd
import pytest

ROOT = Path(__file__).resolve().parents[1]
SYNTH = ROOT / "data" / "synthetic"
REF = ROOT / "data" / "reference"

DATASETS = [
    ("rural_communities", 12), ("aggregate_producer_segments", 600),
    ("aggregate_youth_segments", 600), ("crop_categories", 15),
    ("variety_profiles", 135), ("seed_availability_scenarios", 250),
    ("local_seed_system_profiles", 250), ("variety_adaptation_scenarios", 200),
    ("climate_resilient_matching_scenarios", 200), ("community_seed_bank_profiles", 150),
    ("seed_multiplication_scenarios", 250), ("seed_quality_scenarios", 250),
    ("germination_testing_scenarios", 200), ("seed_processing_scenarios", 200),
    ("seed_storage_inventory_scenarios", 200), ("seed_affordability_scenarios", 200),
    ("seed_distribution_scenarios", 200), ("seed_health_biosecurity_scenarios", 200),
    ("seed_enterprise_scenarios", 200), ("youth_seed_employment_profiles", 400),
    ("seed_literacy_scenarios", 200), ("biodiversity_genetic_resource_scenarios", 150),
    ("emergency_seed_resilience_scenarios", 150), ("seed_policy_procurement_scenarios", 200),
    ("regulatory_instruments", 150), ("regulatory_provisions", 300),
    ("evidence_records", 300), ("policy_interventions", 200), ("evaluation_indicators", 150),
]
