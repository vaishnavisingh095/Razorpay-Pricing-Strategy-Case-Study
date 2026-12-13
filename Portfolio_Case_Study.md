# Portfolio Case Study: Razorpay Payment Gateway Pricing Strategy

**Role:** Product / Business Analyst  
**Stack:** SQL (SQLite), Python (`pandas`, `scipy`, `matplotlib`, `python-pptx`, `reportlab`), Experimentation (CUPED), Power BI Architecture  
**Dataset:** `3,000` merchants, `213,958` transactions (18 months, *100% simulated*) + public competitor benchmarks

---

## The Problem
Cashfree is offering a **0% promotional fee** to new small merchants (`freelancer`, `small_business`, `startup`). Small merchants carry thin short-term margins and process **`61.77%`** of transactions on zero-MDR UPI—yet high switching costs make them Razorpay's future enterprise pipeline. **Should Razorpay run a promotional rate, and what rate floor prevents operating at an actual loss?**

---

## Modelled Hypothesis to Test
The synthetic scenario model makes a **`1.00%` non-UPI promotional rate** a candidate to evaluate in a controlled pilot—not a proven optimal price. The acquisition and retention effects were encoded in the synthetic data generator, so the results demonstrate how I would structure and analyze the test rather than establish real Razorpay behaviour.

**Proposed test:** Evaluate the `1.00%` rate against a suitable control for eligible net-new small-segment sign-ups, with pre-registered contribution, acquisition-quality, retention and guardrail metrics. Validate assumptions using live pilot data before recommending rollout. exclusively for **new** small-segment sign-ups for **2 months**, enforcing segment-level zero-loss floors of **`0.7560%` (freelancers)**, **`0.1584%` (small businesses)**, and **`0.0569%` (startups)**.
* **Expected 2-Month Incremental Contribution:** **`+₹3,03,485.88`** (`₹7.63 Cr` incremental volume, `25%` competitor matching, `₹2` UPI flat fee @ `60%` eligibility).
* **100% Matching Downside (No UPI Fee):** Remains contribution-positive at **`+₹1,06,407.08`**.
* **Why Not `0.00%`?** Matching Cashfree's `0%` yields **`-₹1,212.37`** in-promo incremental contribution (`3m`).

---

## Three Strongest Analytical Findings

### 1. Resolving Right-Censoring in Retention (Kaplan-Meier vs. Naive SQL)
* **Trap Caught:** Naive SQL comparisons (`99% vs 84%` active as of end-of-data, or `106.5 vs 245.7` inactivity days) were severely biased by **right-censoring** because Q1 2026 promo merchants had only 91–180 days of follow-up.
* **Fix & Result:** Escalated to **Kaplan-Meier survival analysis** with Greenwood 95% CIs and a Log-Rank test ($\chi^2 = 69.681$, $p = 6.97 \times 10^{-17}$), establishing **`99.00%` vs. `88.26%`** survival at the equal 180-day horizon.

### 2. Exposing the Exposure-Time Illusion in Price Elasticity (DiD)
* **Trap Caught:** Raw quarterly averages made promo merchants' non-UPI GTV appear to *increase* (`₹1,06,488 → ₹1,61,465`) when their fee jumped from `0%` (Q1) to `2%` (Q2)—simply because Q1 joiners had fewer active days in their signup quarter.
* **Fix & Result:** Normalizing by **active days in quarter** reversed the direction (`-27.2%` promo vs. `-17.6%` non-promo control), revealing a **`-9.6%` net Difference-in-Differences drop** in daily non-UPI GTV at the `2%` price step-up.

### 3. Volume ≠ Profit: Why the Promo Must Exclude Existing Merchants (CUPED A/B Test)
* **Finding:** In a stratified 50/50 merchant-level RCT (`n = 1,473`, $\sigma = ₹3,291.99$) on *existing* small-segment merchants, cutting non-UPI fees from `2.00%` to `1.00%` lifted processed volume **`+48.67%`** ($p = 1.91 \times 10^{-7}$) and retention **`+4.36 pp`** ($p = 0.0032$)—**yet net contribution fell `-₹651.90/merchant` (CUPED, $p = 1.32 \times 10^{-13}$)**, triggering **`STOP`**.
* **Commercial Takeaway:** A 50% rate cut on an existing `2%` base requires **`+100.1%` incremental volume** just to break even—proving why the `1.00%` offer must be restricted strictly to **net-new sign-ups**.
