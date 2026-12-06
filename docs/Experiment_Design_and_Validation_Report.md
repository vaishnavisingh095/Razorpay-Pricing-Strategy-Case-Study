# A/B Test Design & Simulated Validation Report

> **Important Portfolio Distinction:** Because Razorpay's live experiment platform is external, this document pairs a **proposed merchant-level experiment design** (calibrated to real historical variance in `razorpay_case_study.db`) with a **simulated validation** (`experiments/`). Simulated results demonstrate statistical methodology and pre-registered decision logic, not live Razorpay production outcomes.

---

## 1. Hypotheses
* **Business Hypothesis:** Offering eligible small-segment merchants (`freelancer`, `small_business`, `startup`) a `1.00%` non-UPI promotional rate will increase processed volume and retention while improving net contribution per merchant.
* **$H_0$:** $\overline{C}_{\text{Treatment}} - \overline{C}_{\text{Control}} \le 0$
* **$H_1$:** $\overline{C}_{\text{Treatment}} - \overline{C}_{\text{Control}} > 0$

---

## 2. Experiment Design & Stratified Randomization
* **Unit of Randomization & Analysis:** `merchant_id` (prevents inconsistent pricing across transactions for the same merchant and avoids treating correlated transactions as independent samples).
* **Eligible Pool:** `1,473` non-promo small-segment merchants (`freelancer`, `small_business`, `startup`); existing promo merchants excluded.
* **Stratification:** 50/50 split stratified by `segment` and `pre_gtv_quartile` (`experiments/merchant_assignment.csv`).
* **Covariate Balance Verified:** All absolute standardized mean differences (`|SMD|`) are `< 0.04` (`pre_total_gtv`: `0.0340`, `pre_net_contrib`: `0.0171`, `fixed_cost_share_monthly`: `0.0105`).

---

## 3. Metric Hierarchy
* **Primary Metric:** Net Contribution per Randomized Merchant over 2 months ($C_i = R_i - VC_i - FC_i$, including `₹2` UPI flat fee only on `60%` eligible UPI transactions).
* **Secondary Metrics:** Processed payment volume (`processed_volume_inr`), modeled revenue (`revenue_inr`), and merchant retention (`is_retained_active`).
* **Guardrails:** Transaction success rate (`tx_success_rate`) and refund/failure rate (`refund_failure_rate`).

---

## 4. Sample Size, Power & Duration
* **Historical 2-Month Baseline (`n = 1,473`):** Mean net contribution = `₹2,271.05`, Std Dev ($\sigma$) = `₹3,291.99` (skewness `1.86`).
* **Power Sensitivity ($\alpha = 0.05$, Power = `80%`):**
  * MDE `₹500` (`22.02%` lift): `681` per group (`1,362` total — **feasible** within `1,473` pool).
  * MDE `₹400` (`17.61%` lift): `1,064` per group (`2,128` total — exceeds pool).
  * **Max achievable MDE at `n = 736` per group:** **`₹480.77`**.
* **Duration:** At `150` recruited merchants/week and `80%` activation (`120` usable/week), recruitment takes **`11.35 weeks`** plus **`8.57 weeks`** (2-month observation) = **`19.92 weeks`** total (no early stopping on interim peeks).

---

## 5. Simulated Validation Results & Pre-Registered Decision Rule
*Simulated Treatment (`1.00%` non-UPI + `₹2` UPI flat fee, `+35%` volume lift, `+4 pp` retention boost) vs. Control (`2.00%` non-UPI):*

| Metric | Control Mean | Treatment Mean | Diff (95% CI) | p-value | Status |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **Primary: Contribution (`Welch`)** | `₹2,202.21` | `₹1,593.79` | **`-₹608.42`** (`[-₹919.83, -₹297.01]`) | `1.32e-04` | **STOP** |
| **Primary: Contribution (`CUPED`)** | `₹2,223.97` | `₹1,572.06` | **`-₹651.90`** (`[-₹822.86, -₹480.95]`) | `1.32e-13` | **STOP** |
| **Processed Volume** | `₹2,96,311` | `₹4,40,512` | **`+₹1,44,201`** (`+48.67%`) | `1.91e-07` | Higher Vol |
| **Merchant Retention** | `88.99%` | `93.35%` | **`+4.36 pp`** (`+4.90%`) | `3.19e-03` | Higher Ret |
| **Guardrail: Tx Success Rate** | `98.41%` | `98.43%` | `+0.02 pp` | `0.5579` | Healthy |

### Critical Commercial Insight
Even though **processed volume surged `+48.67%`** and **retention improved `+4.36 pp`**, **net contribution fell `-27.63%` (`-₹651.90`/merchant CUPED)**—triggering **`STOP`**!  
**Why:** Cutting non-UPI fees by 50% (`2% → 1%`) on an *existing* merchant base requires **`+100.1%` incremental volume** just to break even (the analysis). This validates the analysis's strict condition: **restrict the `1.00%` promo exclusively to *new* sign-ups (who contribute `+₹3.03 lakh` incremental contribution), never to existing revenue-paying merchants.**
