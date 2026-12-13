# Business Recommendations — Razorpay Pricing Strategy
### A Deeply Reasoned, Self-Challenged Decision Memo

> **Where else this lives:** This root document is the single, direct entry point for leadership. It synthesizes [docs/Business_Recommendation_Memo.md](docs/Business_Recommendation_Memo.md), [reports/Executive_Pricing_Report.pdf](reports/Executive_Pricing_Report.pdf), and [presentations/Leadership_Pricing_Presentation.pptx](presentations/Leadership_Pricing_Presentation.pptx), while explicitly **stress-testing and challenging our own assumptions**.

---

## 1. The Hypothesis to Test (Not a Proven Decision)

The synthetic scenario model makes a **`1.00%` non-UPI promotional rate** a candidate for a controlled pilot, not a proven optimal price. Acquisition and retention effects were deliberately built into the synthetic generator, so the simulated results cannot establish how real Razorpay merchants would behave. The correct conclusion is: **this is how I would test whether a 1.00% offer works**.

**Proposed test:** Run a controlled pilot among eligible net-new small-segment sign-ups, compare against an appropriate control, and pre-register incremental contribution, acquisition quality, retention and risk guardrails. Validate cost and interchange assumptions with real operating data before recommending a rollout. (50% off standard `2.00%`) for **new** small-segment sign-ups (`freelancer`, `small_business`, `startup`) for **2 months**, enforcing segment-level zero-loss rate floors:
* **Freelancers:** **`0.7560%`** (`0.7473%` with `₹2` UPI flat fee @ 60% eligibility)
* **Small Businesses:** **`0.1584%`** (`0.1531%` with `₹2` UPI flat fee)
* **Startups:** **`0.0569%`** (`0.0517%` with `₹2` UPI flat fee)

**Expected 2-Month Financial Impact (the analysis):**
* **Recommended Case (`25%` comp. match, `₹2` UPI flat fee @ 60%):** **`+₹3,03,485.88`** incremental contribution (`₹7.63 Cr` incremental volume; `₹48,56,163.34` total contribution including 3m post-promo).
* **100% Competitor-Matching Downside (`₹0` UPI flat fee):** **`+₹1,06,407.08`** incremental contribution (`₹2.77 Cr` incremental volume).

---

## 2. Challenging Our Own Assumptions (After Deep Reflection)

Before recommending `1.00%` for 2 months, we attacked our own conclusion from five angles:

### Challenge 1: *"If small merchants are tomorrow's enterprise pipeline (the analysis), why not match Cashfree's `0.00%`?"*
* **The Counter-Argument:** In the analysis, `0.00%` (`C4_Deep Cut`) generates **`₹27.75 Cr`** in incremental 3-month volume—double the `₹13.87 Cr` at `1.00%`—and only loses **`-₹1,212.37`** in-promo while building `₹25.87 lakh` in post-promo contribution. Why not swallow `-₹1,212` to win twice as many future enterprise logos?
* **Why `1.00%` is a test candidate (not a proven winner):**
  1. **Unproven 5-Year LTV:** Our dataset only observes **90 days** after the promo ends (`Apr–Jun 2026`), and our daily-normalized DiD already showed a **`-9.6%` drop in daily non-UPI GTV** when the fee jumped from `0%` to `2%`. Counting on unverified multi-year retention to pay back a `0%` subsidy is risky.
  2. **Price-War Asymmetry:** Cashfree's `0%` runs through March 2027. Matching `0%` invites a pure race-to-the-bottom where `₹187.43`/tx barely covers costs, whereas the synthetic scenario model estimates **`+₹5.32 lakh`** in-promo contribution (3m, 0% match) and **`₹241–₹256`/tx**.

### Challenge 2: *"Are our segment rate floors (`0.7560%` / `0.1584%` / `0.0569%`) realistic in production?"*
* **The Honest Self-Critique:** Inside our **simulated dataset**, variable cost is `₹0.15/tx` plus allocated monthly fixed costs (`₹45–₹70/mo`), which mathematically yields `0.0569%–0.7560%` zero-loss floors. In **real-world Razorpay production**, card networks and issuing banks charge *percentage-based interchange* (`~1.2%–1.8%`) on top of fixed costs.
* **What This Means:** Treat `0.7560% / 0.1584% / 0.0569%` as the **exact model floors** for this dataset—and recognize that real-world interchange makes `0.00%` *even more* loss-making in production than in our simulation.

### Challenge 3: *"What if `60%` UPI flat-fee eligibility is wishful thinking (`0%` in reality)?"*
* **The Stress Test:** We ran `DOWNSIDE_Medium Cut` with **`₹0` UPI flat fee** and **`100%` competitor matching**. Even with zero UPI platform-fee revenue, a 2-month `1.00%` promo still generates **`+₹1,06,407.08`** in incremental contribution. Our recommendation does **not** rely on UPI fees to stay profitable.

### Challenge 4: *"Why did our the analysis A/B test trigger `STOP` while the analysis says `Run`?"*
* **The Critical Distinction:** the analysis tested a `1.00%` cut on **existing** baseline merchants (`1,473` historical merchants). Even though volume jumped **`+48.67%`** and retention rose **`+4.36 pp`**, net contribution dropped **`-₹651.90/merchant` (CUPED)** because cutting an *existing* 2% revenue stream in half requires **`+100.1%` incremental volume** just to break even.
* **The Operational Rule:** Never offer the `1.00%` promo to existing merchants. Restrict it **100% to net-new sign-ups** (and verify via the `considered_competitor` onboarding question that $\ge 34.28\%$ are competitive wins rather than organic cannibalization).

### Challenge 5: *"What would make us kill this recommendation immediately?"*
1. **Incremental contribution turns negative (`< ₹0`)** at the 60-day gate.
2. **Organic cannibalization > 65%** (if `considered_competitor = Cashfree` drops well below `34%`, meaning we are paying `1%` margin to merchants who would have joined at `2%` anyway).
3. **Post-promo 180-day survival drops below `88.26%`** (non-promo Kaplan-Meier benchmark) or step-up GTV drop exceeds `-9.6%` DiD.

---

## 3. Proposed Pilot Plan & Pre-Committed Gates

| Gate | Exact Thresholds | Action |
| :--- | :--- | :--- |
| **GO / Extend to Month 3** | 2m Inc. Contrib $\ge +₹3,03,486$ AND Inc. Vol $\ge ₹7.63\text{ Cr}$ AND 90d Survival $\ge 94.70\%$ | Extend promo to Month 3 |
| **HOLD / Audit** | Inc. Contrib between $+₹1,06,407$ and $+₹3,03,486$ OR UPI eligibility $< 60\%$ | Hold extension; audit Cashfree matching |
| **STOP Immediately** | Inc. Contrib $< ₹0$ OR Segment rate $<$ Floor (`0.756% / 0.158% / 0.057%`) OR 180d Surv $< 88.26\%$ | Revert to standard `2.00%` immediately |
