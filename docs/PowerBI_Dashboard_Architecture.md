# Executive Power BI Dashboard Architecture

> **Note:** All standardized CSV data sources are pre-built in `outputs/` with explicit units (`INR`, `ratio`, `pct`) and `run_timestamp` so Power BI Desktop (Windows) can load `Get Data → Folder → outputs/` and refresh cleanly whenever the Python pipeline re-runs.

---

## 1. Five-Page Dashboard Architecture
1. **Page 1 — Executive Overview:** KPI cards (`Processed Volume`, `Gateway Revenue`, `Contribution`, `Contribution Margin`), Baseline vs. Promotional bar chart (`C1–C4`), Payment Method Contribution breakdown, and the the analysis Decision Banner (`Run with conditions: 1.00% for 2m`).
2. **Page 2 — Pricing & Unit Economics:** `baseline_economics.csv` breakdown by `payment_method`, revenue per transaction, variable costs, and UPI flat-fee sensitivity (`60%` eligibility).
3. **Page 3 — Scenario & Sensitivity Analysis:** Interactive slicers (`Promo_Rate_Pct`, `Duration_Mo`, `Comp_Match_Pct`, `UPI_Flat_Fee`), rate-floor comparison (`scenario_rate_floor_breakeven.csv`), and the Rate × Competitor Matching heatmap (`scenario_heatmap_grid.csv`).
4. **Page 4 — A/B Test Results:** Control vs. Treatment contribution (`ab_test_summary.csv`), CUPED 95% CI error bar, volume vs. contribution divergence (`+48.67%` volume vs. `-27.63%` contribution on existing base), guardrails (`ab_test_guardrails.csv`), and `STOP` / `GO` status badge.
5. **Page 5 — Business Recommendations:** `recommendation_summary.csv` with recommended rate (`1.00%`), segment floors (`0.7560%` / `0.1584%` / `0.0569%`), risks, success/failure thresholds, and 60-day rollout gates.

---

## 2. Star Schema Data Model
* **Fact Tables:** `Fact_Economics` (`baseline_economics.csv`), `Fact_Scenarios` (`scenario_matrix_results.csv`, `scenario_heatmap_grid.csv`), `Fact_AB_Test` (`experiments/experiment_metrics.csv`, `ab_test_summary.csv`).
* **Dimension Tables:** `Dim_Scenario` (`Scenario` key), `Dim_PaymentMethod` (`payment_method` key), `Dim_Group` (`Control` / `Treatment` key), `Dim_Segment` (`freelancer`, `small_business`, `startup`).

---

## 3. Core DAX Measures

```dax
Total Processed Volume = SUM(Fact_Economics[volume_inr])
Total Revenue = SUM(Fact_Economics[revenue_inr])
Total Contribution = SUM(Fact_Economics[contribution_inr])
Contribution Margin = DIVIDE([Total Contribution], [Total Processed Volume], 0)
Revenue per Transaction = DIVIDE([Total Revenue], SUM(Fact_Economics[tx_count]), 0)
Incremental Contribution = SUM(Fact_Scenarios[Incremental_Contribution])
```

*(Note: Display Python-calculated `p_value` and `ci_lower`/`ci_upper` directly from `ab_test_summary.csv`—never recompute t-tests from aggregated means.)*
