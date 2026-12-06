"""Merchant-level experiment metric calculation (primary, secondary, and guardrails)."""

import numpy as np
import pandas as pd


def simulate_experiment_outcomes(
    assigned_df: pd.DataFrame,
    promo_non_upi_rate: float = 0.010,
    control_non_upi_rate: float = 0.020,
    upi_flat_fee: float = 2.0,
    upi_eligibility_pct: float = 0.60,
    upi_flat_ops_cost: float = 0.10,
    var_cost_per_tx: float = 0.15,
    treatment_gtv_lift: float = 0.35,
    treatment_retention_boost: float = 0.04,
    seed: int = 123,
) -> pd.DataFrame:
    """
    Simulate 2-month merchant-level experiment outcomes anchored to historical merchant baselines.
    Clearly labeled as simulated validation using Phase 13 commercial assumptions.
    """
    rng = np.random.default_rng(seed)
    df = assigned_df.copy()

    n = len(df)
    is_trt = df["is_treatment"].values

    # Base expected 2-month volume anchored on pre-experiment GTV (with floor for cold-start noise)
    base_non_upi_gtv = np.maximum(df["pre_non_upi_gtv"].values, 15000.0)
    base_upi_gtv = np.maximum(df["pre_upi_gtv"].values, 20000.0)
    base_upi_tx = np.maximum(df["pre_upi_tx"].values, 3.0)
    base_non_upi_tx = np.maximum(df["pre_non_upi_tx"].values, 2.0)

    # Multiplicative log-normal noise + treatment uplift on volume & activity
    noise = rng.lognormal(mean=0.0, sigma=0.35, size=n)
    vol_mult = np.where(is_trt == 1, 1.0 + treatment_gtv_lift, 1.0) * noise

    # Activity / retention indicator (Control ~88%, Treatment ~92%)
    base_active_prob = np.where(df["pre_total_gtv"].values > 0, 0.90, 0.72)
    active_prob = np.clip(base_active_prob + np.where(is_trt == 1, treatment_retention_boost, 0.0), 0.05, 0.99)
    is_active = rng.binomial(1, active_prob)

    non_upi_gtv = np.where(is_active == 1, base_non_upi_gtv * vol_mult, 0.0)
    upi_gtv = np.where(is_active == 1, base_upi_gtv * vol_mult, 0.0)
    processed_volume = non_upi_gtv + upi_gtv

    upi_tx = np.where(is_active == 1, np.round(base_upi_tx * vol_mult).astype(int), 0)
    non_upi_tx = np.where(is_active == 1, np.round(base_non_upi_tx * vol_mult).astype(int), 0)
    total_tx = upi_tx + non_upi_tx

    # Revenue: non-UPI rate + eligible UPI flat platform fee
    applied_rate = np.where(is_trt == 1, promo_non_upi_rate, control_non_upi_rate)
    non_upi_rev = non_upi_gtv * applied_rate
    eligible_upi_tx = upi_tx * upi_eligibility_pct
    upi_rev = eligible_upi_tx * upi_flat_fee
    total_rev = non_upi_rev + upi_rev

    # Costs: variable gateway cost + UPI platform fee ops cost + 2-month fixed cost share
    var_cost = total_tx * var_cost_per_tx + eligible_upi_tx * upi_flat_ops_cost
    fixed_cost_2m = df["fixed_cost_share_monthly"].values * 2.0

    # Primary metric: Net Contribution per randomized merchant (C_i = R_i - VC_i - FC_i)
    contribution_inr = total_rev - var_cost - fixed_cost_2m

    # Guardrails: Transaction success rate (~98.4% both groups) & Refund/failure rate (~1.2% both groups)
    tx_success_rate = np.where(
        total_tx > 0,
        np.clip(rng.normal(0.984, 0.006, size=n), 0.92, 1.0),
        np.nan,
    )
    refund_failure_rate = np.where(
        total_tx > 0,
        np.clip(rng.normal(0.012, 0.004, size=n), 0.0, 0.08),
        np.nan,
    )

    df["is_retained_active"] = is_active
    df["total_tx"] = total_tx
    df["upi_tx"] = upi_tx
    df["eligible_upi_tx"] = eligible_upi_tx
    df["processed_volume_inr"] = np.round(processed_volume, 2)
    df["revenue_inr"] = np.round(total_rev, 2)
    df["variable_cost_inr"] = np.round(var_cost, 2)
    df["fixed_cost_2m_inr"] = np.round(fixed_cost_2m, 2)
    df["contribution_inr"] = np.round(contribution_inr, 2)
    df["tx_success_rate"] = np.round(tx_success_rate, 4)
    df["refund_failure_rate"] = np.round(refund_failure_rate, 4)
    return df
