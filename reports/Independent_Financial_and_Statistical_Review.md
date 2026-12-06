# Independent Financial & Statistical Review

**Review Scope:** End-to-end verification of financial formulas, unit consistency, statistical tests, and experimental design across `data/`, `notebooks/01–06`, `src/*.py`, `outputs/*.csv`, `reports/`, and `presentations/`.

---

## 1. Financial Review

| Check | Formula / Method Verified | Result | Status |
| :--- | :--- | :--- | :---: |
| **Baseline Reconciliation** | `Revenue - Variable Cost` (`₹52,30,951.73 - ₹2,976.59`) | `₹52,27,975.14` (`0.7675%` margin on `₹68,12,06,336.34` GTV) | **PASS** |
| **Per-Method Rounding Variance** | Sum of rounded rows in `outputs/baseline_economics.csv` | `₹52,27,975.15` (`₹0.01` rounding variance vs. unrounded total) | **PASS (Minor)** |
| **UPI Flat-Fee Non-Double-Counting** | $R_{\text{UPI}} = V_{\text{UPI}} \cdot r_{\text{UPI}} + N_{\text{elig}} \cdot f_{\text{UPI}}$ (`60%` eligibility, `₹0.10/tx` ops cost) | Historical baseline frozen at `₹0`; flat fee isolated to scenarios | **PASS** |
| **Fixed-Cost CTE Aggregation** | Separate `m_seg` and `t_seg` CTEs before join | Exact `₹4,38,335.22` (`₹1,21,388.67 + ₹1,88,016.63 + ₹1,28,929.92`) | **PASS** |
| **Rate Floor Consistency** | `(Var Cost + Fixed Cost - Net UPI Flat Contrib) / Non-UPI GTV` | `0.7560% / 0.1584% / 0.0569%` (no UPI fee); `0.7473% / 0.1531% / 0.0517%` (with `₹2` UPI) | **PASS** |
| **Break-Even Volume Logic** | $V_{\text{inc}} = V_0 (c_0 / c_1 - 1)$ at `1.00%` on existing base | `₹68.22 Cr` (`+100.1%`) over 3m / `₹45.48 Cr` over 2m | **PASS** |

---

## 2. Statistical Review

| Check | Method & Parameters Verified | Result | Status |
| :--- | :--- | :--- | :---: |
| **H1 Seasonality Control** | Q1 2026 (`365.67/mo`) vs. FY25 (`122.75/mo`) & Jan–Mar 2025 (`131, 107, 117`) | Rules out Q1 seasonality in dataset (planted uplift noted) | **PASS** |
| **H2 Right-Censoring Resolution** | Kaplan-Meier + Greenwood 95% CI + Log-Rank test (`n = 2,570`) | $\chi^2 = 69.681$, $p = 1.11 \times 10^{-16}$; 180d survival `99.00%` vs `88.26%` | **PASS** |
| **Price Elasticity DiD** | Daily-normalized Q1 (`0%`) → Q2 (`2%`) non-UPI GTV vs. non-promo control | `-27.2%` promo vs. `-17.6%` control = **`-9.6%` net DiD** | **PASS** |
| **Stratified RCT Balance** | 50/50 split (`n = 1,473`) by `segment` × `pre_gtv_quartile` | All covariates `|SMD| < 0.04` (`0.0105` to `0.0340`) | **PASS** |
| **Power & Sample Size** | $\alpha = 0.05$, Power = `80%`, empirical $\sigma = ₹3,291.99$ | MDE `₹500` → `681/grp` (`1,362` total, feasible); max MDE at `736/grp` = `₹480.77` | **PASS** |
| **CUPED Variance Reduction** | Pre-experiment covariate `pre_contrib_ex_fixed` ($\theta = 0.7696$) | SE reduced `45.1%` (`₹158.75 → ₹87.15`); effect `-₹651.90` ($p = 1.32 \times 10^{-13}$) → `STOP` | **PASS** |

---

## 3. Reviewer Sign-Off
All financial equations, unit conversions, and statistical tests are **mathematically sound, internally consistent, and reproducible**. Key external-validity caveats (synthetic dataset, `₹0.15/tx` flat variable cost vs. real-world percentage interchange, and `60%` UPI eligibility assumption) are transparently documented.
