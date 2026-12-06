"""Sample size and statistical power calculations for merchant-level A/B testing."""

import math
import numpy as np
import pandas as pd
from scipy import stats


def two_sample_continuous_n(
    sigma: float,
    mde: float,
    alpha: float = 0.05,
    power: float = 0.80,
) -> int:
    """Calculate equal-sized per-group sample size for a two-sided t-test."""
    if mde <= 0 or sigma <= 0:
        raise ValueError("sigma and mde must be positive.")
    z_alpha = stats.norm.ppf(1.0 - alpha / 2.0)
    z_beta = stats.norm.ppf(power)
    n = (2.0 * ((z_alpha + z_beta) ** 2) * (sigma ** 2)) / (mde ** 2)
    return int(math.ceil(n))


def minimum_detectable_effect(
    sigma: float,
    n_per_group: int,
    alpha: float = 0.05,
    power: float = 0.80,
) -> float:
    """Compute the MDE achievable given a fixed per-group sample size."""
    z_alpha = stats.norm.ppf(1.0 - alpha / 2.0)
    z_beta = stats.norm.ppf(power)
    return float((z_alpha + z_beta) * sigma * math.sqrt(2.0 / n_per_group))


def power_sensitivity_table(
    sigma: float,
    baseline_mean: float,
    mde_values: list[float],
    available_total_merchants: int,
    alpha: float = 0.05,
    power: float = 0.80,
) -> pd.DataFrame:
    """Generate a power-analysis table across candidate MDEs."""
    rows = []
    for mde in mde_values:
        n_grp = two_sample_continuous_n(sigma=sigma, mde=mde, alpha=alpha, power=power)
        n_tot = n_grp * 2
        rows.append({
            "mde_inr": round(mde, 2),
            "mde_rel_pct": round(mde / baseline_mean * 100.0, 2) if baseline_mean != 0 else np.nan,
            "sigma_inr": round(sigma, 2),
            "n_per_group": n_grp,
            "total_required": n_tot,
            "feasible_within_pool": n_tot <= available_total_merchants,
        })
    return pd.DataFrame(rows)


def estimate_duration_weeks(
    total_required: int,
    weekly_recruit_rate: float,
    activation_rate: float = 0.80,
    observation_weeks: float = 8.57,
) -> dict:
    """Separate recruitment duration from observation window."""
    usable_per_week = weekly_recruit_rate * activation_rate
    recruit_weeks = total_required / usable_per_week
    return {
        "total_required_merchants": total_required,
        "weekly_recruit_rate": weekly_recruit_rate,
        "activation_rate": activation_rate,
        "recruitment_weeks": round(recruit_weeks, 2),
        "observation_weeks": round(observation_weeks, 2),
        "total_duration_weeks": round(recruit_weeks + observation_weeks, 2),
    }
