"""Statistical testing (Welch's t-test, CUPED regression adjustment) and GO/ITERATE/STOP rules."""

import numpy as np
import pandas as pd
from scipy import stats


def welch_ab_test(df: pd.DataFrame, metric_col: str = "contribution_inr", alpha: float = 0.05) -> dict:
    """Run two-sample Welch's t-test and compute 95% confidence interval."""
    ctrl = df.loc[df["is_treatment"] == 0, metric_col].dropna().values
    trt = df.loc[df["is_treatment"] == 1, metric_col].dropna().values

    m_c, m_t = float(np.mean(ctrl)), float(np.mean(trt))
    v_c, v_t = float(np.var(ctrl, ddof=1)), float(np.var(trt, ddof=1))
    n_c, n_t = len(ctrl), len(trt)

    diff = m_t - m_c
    se = float(np.sqrt(v_c / n_c + v_t / n_t))
    t_stat, p_val = stats.ttest_ind(trt, ctrl, equal_var=False)

    # Welch-Satterthwaite degrees of freedom
    df_ws = ((v_c / n_c + v_t / n_t) ** 2) / (
        ((v_c / n_c) ** 2) / (n_c - 1) + ((v_t / n_t) ** 2) / (n_t - 1)
    )
    t_crit = float(stats.t.ppf(1.0 - alpha / 2.0, df=df_ws))
    ci_low, ci_high = diff - t_crit * se, diff + t_crit * se

    return {
        "metric": metric_col,
        "n_control": n_c,
        "n_treatment": n_t,
        "control_mean": round(m_c, 4),
        "treatment_mean": round(m_t, 4),
        "effect_diff": round(diff, 4),
        "rel_lift_pct": round(diff / m_c * 100.0, 2) if m_c != 0 else np.nan,
        "std_error": round(se, 4),
        "ci_lower": round(ci_low, 4),
        "ci_upper": round(ci_high, 4),
        "t_stat": round(float(t_stat), 4),
        "p_value": float(p_val),
        "stat_significant": bool(p_val < alpha),
    }


def cuped_adjusted_test(
    df: pd.DataFrame,
    metric_col: str = "contribution_inr",
    covariate_col: str = "pre_contrib_ex_fixed",
    alpha: float = 0.05,
) -> dict:
    """Apply CUPED variance reduction using pre-experiment merchant contribution."""
    y = df[metric_col].values
    x = df[covariate_col].values
    cov_xy = np.cov(y, x, ddof=1)[0, 1]
    var_x = np.var(x, ddof=1)
    theta = cov_xy / var_x if var_x > 0 else 0.0

    df_cuped = df.copy()
    df_cuped["y_cuped"] = y - theta * (x - np.mean(x))
    res = welch_ab_test(df_cuped, metric_col="y_cuped", alpha=alpha)
    res["metric"] = f"{metric_col}_CUPED"
    res["cuped_theta"] = round(float(theta), 4)
    return res


def evaluate_decision_rule(
    primary_res: dict,
    guardrails_df: pd.DataFrame,
    go_min_effect_inr: float = 200.0,
    stop_loss_inr: float = 0.0,
    max_success_drop_pp: float = -0.01,
) -> str:
    """Apply pre-registered GO / ITERATE / STOP decision framework."""
    eff = primary_res["effect_diff"]
    p_val = primary_res["p_value"]
    ci_low = primary_res["ci_lower"]

    tx_succ_diff = float(
        guardrails_df.loc[guardrails_df["metric"] == "tx_success_rate", "effect_diff"].iloc[0]
    )

    if eff <= stop_loss_inr or tx_succ_diff < max_success_drop_pp:
        return "STOP"
    if p_val < 0.05 and eff >= go_min_effect_inr and ci_low > 0 and tx_succ_diff >= max_success_drop_pp:
        return "GO"
    return "ITERATE"
