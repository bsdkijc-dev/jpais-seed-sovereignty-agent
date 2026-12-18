"""Distributional & Economic Seed-Justice Simulation Engine (synthetic only)."""
from __future__ import annotations
import pandas as pd

def run_simulations(data_dir: str) -> dict:
    aff = pd.read_csv(f"{data_dir}/seed_affordability_scenarios.csv")
    csb = pd.read_csv(f"{data_dir}/community_seed_bank_profiles.csv")
    ent = pd.read_csv(f"{data_dir}/seed_enterprise_scenarios.csv")
    emp = pd.read_csv(f"{data_dir}/youth_seed_employment_profiles.csv")
    emr = pd.read_csv(f"{data_dir}/emergency_seed_resilience_scenarios.csv")
    sto = pd.read_csv(f"{data_dir}/seed_storage_inventory_scenarios.csv")

    return {
        "data_origin": "synthetic_simulation_only",
        "affordability": {
            "scenarios": len(aff),
            "mean_baseline_cost_idr_per_kg": round(float(aff["baseline_seed_cost_idr_per_kg"].mean()), 0),
            "mean_transport_cost_idr_per_kg": round(float(aff["transport_cost_idr_per_kg"].mean()), 0),
            "mean_coop_discount_assumed_pct": round(float(aff["coop_bulk_discount_assumed_pct"].mean()), 2),
        },
        "seed_banks": {
            "profiles": len(csb),
            "mean_operating_cost_idr": round(float(csb["annual_operating_cost_idr"].mean()), 0),
            "mean_readiness_score_pct": round(float(csb["readiness_score_pct"].mean()), 2),
            "mean_viability_loss_pct": round(float(csb["viability_loss_pct"].mean()), 2),
        },
        "enterprises": {
            "scenarios": len(ent),
            "viable_under_stress_count": int(ent["viable_under_stress_flag"].sum()),
            "viable_under_stress_pct": round(float(ent["viable_under_stress_flag"].mean() * 100), 2),
            "mean_revenue_to_cost_ratio": round(float(ent["revenue_to_cost_ratio"].mean()), 3),
        },
        "youth_employment": {
            "profiles": len(emp),
            "distinct_paid_roles": int(emp["youth_role"].nunique()),
            "paid_share_pct": round(float(emp["is_paid_work"].mean() * 100), 2),
            "mean_monthly_hours": round(float(emp["estimated_hours_per_month"].mean()), 1),
            "mean_illustrative_monthly_pay_idr": round(float(emp["illustrative_monthly_pay_idr"].mean()), 0),
        },
        "resilience_and_storage": {
            "emergency_scenarios": len(emr),
            "mean_reserve_coverage_days": round(float(emr["reserve_coverage_days"].mean()), 1),
            "mean_post_harvest_loss_pct": round(float(sto["post_harvest_loss_pct"].mean()), 2),
        },
    }
