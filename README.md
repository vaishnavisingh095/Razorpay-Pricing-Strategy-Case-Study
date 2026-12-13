# Razorpay Payment Gateway Pricing Strategy
### Payment Gateway Pricing Strategy & Unit Economics | SQL, Python, Experimentation and Business Analytics

> "Should Razorpay match Cashfree's 0% promotional rate for small merchants—and what rate floor prevents processing them at an actual loss?"

*(Disclaimer: Public company and competitor figures are from public research. All merchant and transaction data in `data/` is **100% simulated** to demonstrate analytical methodology.)*

---

## 🎯 Business Problem

**Evidence boundary:** This is a synthetic case study. The simulated acquisition and retention effects were deliberately encoded in the data generator. The analysis demonstrates how I would frame, model and test a pricing hypothesis; it does not prove that a `1.00%` rate is optimal for Razorpay or predict live merchant behaviour.

Cashfree is offering a **0% promotional fee** to new small merchants (through March 2027). Small merchants (`freelancer`, `small_business`, `startup`) generate thin short-term margins and process **`61.77%`** of their transactions on zero-MDR UPI, but high integration switching costs make them Razorpay's **future enterprise pipeline**. Razorpay must decide whether to run a limited-time promotional rate, at what rate floor, and for how long—without destroying contribution economics.

---

## 🔬 Methodology

1. **SQL Hypothesis Testing (`notebooks/02`):** Tested acquisition uplift & Q1 seasonality (H1), churn-timing buckets & right-censoring (H2), promo vs. non-promo profitability (H3), Cashfree consideration share (H4), and 6-month referral self-joins (H5) across `3,000` merchants and `213,958` transactions.
2. **Survival Analysis & DiD Elasticity (`notebooks/03–04`):** Resolved H2 right-censoring with **Kaplan-Meier survival curves** and a **Log-Rank test**, and measured Q1 (`0%`) → Q2 (`2%`) fee-jump elasticity via **daily-normalized Difference-in-Differences (DiD)**.
3. **Scenario Modeling (`notebooks/05`):** Froze a single Q1 2026 baseline (`₹68.12 Cr` GTV, `₹52.28 L` contribution) and modeled 15 scenarios across **duration** (`1–6m`), **competitor matching** (`0%–100%`), **rate depth** (`2.0%–0.0%`), and **UPI flat platform fees** (`₹2` @ `60%` eligibility).
4. **A/B Test Design & Validation (`notebooks/06`, `src/*.py`):** Designed a stratified 50/50 merchant-level RCT (`n = 1,473`) with power analysis, CUPED variance reduction, and pre-registered `GO / ITERATE / STOP` gates.

---

## 📊 Key Findings

* **Modelled hypothesis to test:** The scenario model makes **`1.00%` non-UPI promotional pricing** a candidate for a controlled pilot exclusively for **new** small-segment sign-ups for **2 months**, enforcing segment floors of **`0.7560%` (freelancers)**, **`0.1584%` (small businesses)**, and **`0.0569%` (startups)**. Expected 2m incremental contribution is **`+₹3,03,485.88`** (**`+₹1,06,407.08`** under 100% competitor-matching downside).
* **Do Not Match `0%`:** Matching `0%` yields **`-₹1,212.37`** in-promo incremental contribution, whereas `1.00%` maximizes in-promo incremental contribution (`+₹5.32 L` over 3m, 0% match).
* **Retention & Observational DiD:** 180-day Kaplan-Meier survival is **`99.00%` vs `88.26%`** ($p = 6.97 \times 10^{-17}$); daily-normalized observational DiD shows a **`-9.6%`** point estimate (`p = 0.2417`, parallel trends untestable) in daily non-UPI GTV at the post-promo `2%` step-up.
* **Volume ≠ Profit (Simulated RCT):** Simulated merchant-level randomized controlled experiment on *existing* merchants (`n = 1,473`) lifted volume **`+48.67%`** but cut CUPED contribution by **`-₹651.90/merchant`** ($p = 1.32 \times 10^{-13}$, **`STOP`**), suggesting a test should distinguish net-new sign-ups from existing merchants; this simulated result is not causal evidence about live Razorpay merchants.

![Scenario Comparison](images/06_scenario_comparison.png)
![Rate vs Competitor Matching Heatmap](images/08_duration_competitor_heatmap.png)

---

## ⚠️ Limitations

* **Simulated Dataset:** Acquisition (`2.98×`) and retention effects were built into the synthetic generator; results validate analytical method, not live Razorpay performance.
* **Flat Variable Cost vs. Interchange:** The dataset models `₹0.15/tx` variable cost; real-world percentage card interchange would raise actual card rate floors.
* **Modeled Commercial Assumptions:** `60%` UPI flat-fee eligibility and `70%` competitor-matching volume erosion require live pilot validation.
* **Power BI Desktop:** Architecture-ready, implementation pending (requires Windows Power BI Desktop for `.pbix`; standardized CSVs, Star Schema, and DAX measures are pre-built in `outputs/` and `docs/PowerBI_Dashboard_Architecture.md`).

---

## 📁 Deliverables

* **Quick Read & Guides:** [Portfolio_Case_Study.md](Portfolio_Case_Study.md) | [Business_Recommendations.md](Business_Recommendations.md) | [REPRODUCIBILITY.md](REPRODUCIBILITY.md) | [PRODUCTION_READINESS.md](PRODUCTION_READINESS.md)
* **Notebooks (`notebooks/`):** `01_Data_Exploration_and_Schema.ipynb` through `06_AB_Test_Design_and_Validation.ipynb`
* **Reports (`reports/`):** [Executive_Pricing_Report.pdf](reports/Executive_Pricing_Report.pdf), [Executive_Pricing_Report.md](reports/Executive_Pricing_Report.md), [Cross_Deliverable_Reconciliation.md](reports/Cross_Deliverable_Reconciliation.md), [Source_Traceability_Matrix.md](reports/Source_Traceability_Matrix.md), [Internal_Methodology_Notes.md](reports/Internal_Methodology_Notes.md)
* **Presentation (`presentations/`):** [Leadership_Pricing_Presentation.pptx](presentations/Leadership_Pricing_Presentation.pptx), [Slide_Content_Summary.md](presentations/Slide_Content_Summary.md), [Speaker_Notes.md](presentations/Speaker_Notes.md)
* **Architecture & Docs (`docs/`):** [External_Sources.md](docs/External_Sources.md), [ER_Diagram.png](docs/ER_Diagram.png), [ER_Diagram.mmd](docs/ER_Diagram.mmd), [Data_Dictionary.md](docs/Data_Dictionary.md), [Data_Model_Documentation.md](docs/Data_Model_Documentation.md), [Data_Lineage.md](docs/Data_Lineage.md), [Decision_and_Assumption_Log.md](docs/Decision_and_Assumption_Log.md), [PowerBI_Dashboard_Architecture.md](docs/PowerBI_Dashboard_Architecture.md)
* **Code & Data:** `src/*.py`, `experiments/*`, `outputs/*.csv`, `images/*.png`, `data/razorpay_case_study.db`

---

## 🚀 How to Run

```bash
pip install -r requirements.txt
cd notebooks
jupyter notebook
```
