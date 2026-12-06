# Final Project Audit — Razorpay Payment Gateway Pricing Strategy

**Audit Scope:** Full cross-deliverable review across `data/`, `notebooks/01–06`, `src/*.py`, `experiments/`, `outputs/`, `reports/`, `presentations/`, and `docs/`.

---

## 1. Cross-Deliverable Reconciliation Summary

| Metric | Python / SQLite | `outputs/` CSVs | the analysis Report & PDF | the analysis Presentation | Status |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **Baseline Volume (3m)** | `₹68,12,06,336.34` | `₹68,12,06,336.34` | `₹68,12,06,336.34` | `₹68.12 Cr` | **Reconciled** |
| **Baseline Revenue (3m)** | `₹52,30,951.73` | `₹52,30,951.73` | `₹52,30,951.73` | `₹52,30,951.73` | **Reconciled** |
| **Baseline Contribution (3m)** | `₹52,27,975.14` | `₹52,27,975.14` | `₹52,27,975.14` | `₹52,27,975.14` | **Reconciled** |
| **REC Inc. Contribution (2m)** | `+₹3,03,485.88` | `+₹3,03,485.88` | `+₹3,03,485.88` | `+₹3.03 Lakh` | **Reconciled** |
| **Downside Inc. Contrib (2m)** | `+₹1,06,407.08` | `+₹1,06,407.08` | `+₹1,06,407.08` | `+₹1.06 Lakh` | **Reconciled** |
| **Rate Floors (No UPI Fee)** | `0.7560% / 0.1584% / 0.0569%` | `0.7560% / 0.1584% / 0.0569%` | `0.7560% / 0.1584% / 0.0569%` | `0.7560% / 0.1584% / 0.0569%` | **Reconciled** |
| **A/B CUPED Effect (Existing)** | `-₹651.90` ($p=1.32\text{e-}13$) | `-₹651.9036` | `-₹651.90` | `-₹651.90` | **Reconciled** |

---

## 2. Audit Findings by Severity

### Critical Issues
* **None remaining.** All earlier critical/high issues (Section 7 churn-timing bucket filter, H3 fixed-cost CTE join bug, and DiD exposure-time normalization) were resolved and re-executed prior to the analysis/18.

### High Issues
* **None remaining.**

### Medium Issues
1. **Power BI `.pbix` Binary Not Built on macOS**
   * **File & Location:** `docs/PowerBI_Dashboard_Architecture.md`, `outputs/*.csv`
   * **What is wrong:** Power BI Desktop is Windows-only, so a `.pbix` file does not exist in `dashboard/` yet.
   * **Why it matters:** Executives cannot open a `.pbix` file directly until imported on Windows.
   * **Recommended correction:** Open Power BI Desktop on Windows, run `Get Data → Folder → outputs/`, and apply the Star Schema & DAX measures in `docs/PowerBI_Dashboard_Architecture.md`.
   * **Validation method:** Verify `Total Contribution` reconciles to `₹52,27,975.14` (baseline) and `+₹3,03,485.88` (`REC_Medium Cut`).

2. **Simulated Data & Assumption Sensitivity**
   * **File & Location:** `data/razorpay_case_study.db`, `experiments/experiment_metrics.csv`
   * **What is wrong:** Transaction data and A/B test outcomes are synthetic; `60%` UPI flat-fee eligibility and `70%` competitor-matching erosion are modeled assumptions.
   * **Why it matters:** External validity depends on validating these assumptions in a live 2-month pilot.
   * **Recommended correction:** Clearly preserved simulated disclosures across `README.md`, `Executive_Pricing_Report.pdf`, `Leadership_Pricing_Presentation.pptx`, and `Experiment_Design_and_Validation_Report.md`.

### Low Issues
1. **`₹0.01` Rounding Difference in `baseline_economics.csv`**
   * **File & Location:** `outputs/baseline_economics.csv` vs. `outputs/scenario_baseline.csv`
   * **What is wrong:** Summing rounded per-payment-method `contribution_inr` rows gives `₹52,27,975.15`, whereas unrounded total `revenue - variable_costs` gives `₹52,27,975.14`.
   * **Why it matters:** Minor `₹0.01` rounding variance; does not affect any percentage, decision, or rate floor.

---

## 3. Audit Conclusion
**0 Critical** and **0 High** issues remain. The repository is **reproducible, financially reconciled, and complete across all 18 phases**.
