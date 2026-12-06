# Source-to-Report Traceability Matrix

Every financial figure, statistical metric, and strategic conclusion in `Executive_Pricing_Report.md` and `Executive_Pricing_Report.pdf` traces directly to a validated file in this repository.

| Report Metric / Conclusion | Exact Reported Value | Authoritative Source File | Notebook / Script |
| :--- | :--- | :--- | :--- |
| **Total Simulated Dataset** | `3,000` merchants, `213,958` transactions (`2025-01-01` to `2026-06-30`) | `data/razorpay_case_study.db` | `01_Data_Exploration_and_Schema.ipynb` |
| **Frozen 3-Mo Baseline Volume** | `₹68,12,06,336.34` (`₹68.12 Cr`) | `outputs/scenario_baseline.csv` | `05_Scenario_Modeling_and_Sensitivity.ipynb` |
| **Frozen 3-Mo Baseline Revenue** | `₹52,30,951.73` (`₹52.31 L`) | `outputs/scenario_baseline.csv` | `05_Scenario_Modeling_and_Sensitivity.ipynb` |
| **Frozen 3-Mo Baseline Variable Cost** | `₹2,976.59` | `outputs/scenario_baseline.csv` | `05_Scenario_Modeling_and_Sensitivity.ipynb` |
| **Frozen 3-Mo Baseline Contribution** | `₹52,27,975.14` (`0.7675%` margin) | `outputs/scenario_baseline.csv` | `05_Scenario_Modeling_and_Sensitivity.ipynb` |
| **Frozen Baseline UPI Econ** | `₹0.00` rev, `-₹1,839.03` contrib (`12,241` tx, `₹41.97 Cr`) | `outputs/baseline_economics.csv` | `05_Scenario_Modeling_and_Sensitivity.ipynb` |
| **Card / Netbanking / Wallet Contrib** | `₹27.02 L` / `₹11.44 L` / `₹8.24 L` | `outputs/baseline_economics.csv` | `05_Scenario_Modeling_and_Sensitivity.ipynb` |
| **H1 Sign-Up Uplift** | `122.75/mo` → `365.67/mo` (`2.98×`); Jan–Mar 2025 flat (`131, 107, 117`) | `outputs/h1_acquisition_monthly.csv` | `02_SQL_Hypothesis_Testing_H1_H5.ipynb` |
| **H2 Churned Merchants (Fixed)** | `317` churned (`306` non-promo, `11` promo); right-censored | `outputs/h2_churned_timing_buckets.csv` | `02_SQL_Hypothesis_Testing_H1_H5.ipynb` |
| **H2 Kaplan-Meier 180d Survival** | `99.00%` promo vs. `88.26%` non-promo ($p = 6.97 \times 10^{-17}$) | `outputs/km_survival_horizons.csv` | `03_Survival_Analysis_Retention.ipynb` |
| **H3 Q1 Promo-Only Loss** | `-₹1,88,576.94` (3m fixed) / `-₹95,555.64` (pro-rated) | `outputs/h3_profitability_split.csv` | `02_SQL_Hypothesis_Testing_H1_H5.ipynb` |
| **H3 Blended Segment Profit** | `₹47,88,408.30` | `outputs/h3_profitability_split.csv` | `02_SQL_Hypothesis_Testing_H1_H5.ipynb` |
| **H4 Cashfree Share** | `34.28%` all (`40.69%` non-NULL, `78.33%` named) | `outputs/h4_competitive_response.csv` | `02_SQL_Hypothesis_Testing_H1_H5.ipynb` |
| **H5 6-Month Referral Rate** | `2.64%` promo vs. `13.03%` non-promo | `outputs/h5_referral_rates.csv` | `02_SQL_Hypothesis_Testing_H1_H5.ipynb` |
| **Q1→Q2 Observational DiD Estimate** | `-27.2%` promo vs `-17.6%` control = **`-9.6%` net DiD** | `outputs/price_elasticity_did.csv` | `04_Price_Elasticity_and_Rate_Floor.ipynb` |
| **Segment Rate Floors (No UPI Fee)** | `0.7560%` freelancer, `0.1584%` SMB, `0.0569%` startup | `outputs/scenario_rate_floor_breakeven.csv` | `05_Scenario_Modeling_and_Sensitivity.ipynb` |
| **Segment Rate Floors (₹2 UPI @ 60%)** | `0.7473%` freelancer, `0.1531%` SMB, `0.0517%` startup | `outputs/scenario_rate_floor_breakeven.csv` | `05_Scenario_Modeling_and_Sensitivity.ipynb` |
| **Recommended Scenario (`REC_Medium Cut`)** | `1.00%`, `2m`, `25%` match, `₹2` UPI: `+₹3,03,485.88` inc. contrib | `outputs/scenario_matrix_results.csv` | `05_Scenario_Modeling_and_Sensitivity.ipynb` |
| **Matching Downside (`DOWNSIDE_Medium Cut`)** | `1.00%`, `2m`, `100%` match, `₹0` UPI: `+₹1,06,407.08` inc. contrib | `outputs/scenario_matrix_results.csv` | `05_Scenario_Modeling_and_Sensitivity.ipynb` |
| **Break-Even Vol on Existing Base** | `₹68.22 Cr` (3m) / `₹45.48 Cr` (2m) at `1.00%` | `outputs/scenario_matrix_results.csv` | `05_Scenario_Modeling_and_Sensitivity.ipynb` |
| **A/B Test Power & Duration** | `n = 1,473` pool, $\sigma = ₹3,291.99$, MDE `₹500` → `681/grp`, `19.92w` | `outputs/ab_test_summary.csv` | `06_AB_Test_Design_and_Validation.ipynb` |
| **Simulated A/B Test (Existing Base)** | `+48.67%` vol, `-₹651.90` CUPED contrib ($p = 1.32 \times 10^{-13}$) → `STOP` | `outputs/ab_test_summary.csv` | `06_AB_Test_Design_and_Validation.ipynb` |
