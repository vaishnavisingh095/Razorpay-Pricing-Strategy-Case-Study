"""Stratified merchant-level randomization and balance verification."""

import numpy as np
import pandas as pd


def assign_stratified_ab(
    merchants_df: pd.DataFrame,
    strata_cols: list[str],
    treatment_share: float = 0.50,
    seed: int = 42,
) -> pd.DataFrame:
    """Randomly assign merchants to Control (0) or Treatment (1) within strata."""
    rng = np.random.default_rng(seed)
    df = merchants_df.copy()

    df["is_treatment"] = 0
    for _, idx in df.groupby(strata_cols).groups.items():
        idx_arr = np.array(list(idx))
        n = len(idx_arr)
        perm = rng.permutation(n)
        n_treat = int(round(n * treatment_share))
        df.loc[idx_arr[perm[:n_treat]], "is_treatment"] = 1

    df["treatment_group"] = np.where(df["is_treatment"] == 1, "Treatment", "Control")
    return df.reset_index(drop=True)


def check_balance(assigned_df: pd.DataFrame, numeric_cols: list[str]) -> pd.DataFrame:
    """Verify covariate balance between Control and Treatment using standardized mean difference."""
    ctrl = assigned_df[assigned_df["is_treatment"] == 0]
    trt = assigned_df[assigned_df["is_treatment"] == 1]
    rows = []
    for col in numeric_cols:
        m_c, s_c = ctrl[col].mean(), ctrl[col].std(ddof=1)
        m_t, s_t = trt[col].mean(), trt[col].std(ddof=1)
        pooled_sd = np.sqrt((s_c ** 2 + s_t ** 2) / 2.0)
        smd = (m_t - m_c) / pooled_sd if pooled_sd > 0 else 0.0
        rows.append({
            "covariate": col,
            "control_mean": round(m_c, 2),
            "treatment_mean": round(m_t, 2),
            "diff": round(m_t - m_c, 2),
            "std_mean_diff": round(smd, 4),
            "balanced_abs_smd_lt_0_1": abs(smd) < 0.10,
        })
    return pd.DataFrame(rows)
