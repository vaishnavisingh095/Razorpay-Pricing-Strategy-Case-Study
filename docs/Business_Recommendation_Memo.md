# Razorpay Payment Gateway Pricing Strategy
## Promotional Pricing Recommendation Memo

---

## Traceability: Separating Facts, Assumptions, and Model Outputs

1. **Historical Facts (Observed in `razorpay_case_study.db`, Q1–Q2 2026):**
   * Frozen Q1 2026 non-promo baseline (`1,294` active small-segment merchants, `19,816` tx): **`₹68,12,06,336.34`** processed volume (`61.61%` UPI volume, `61.77%` UPI tx share), **`₹52,30,951.73`** revenue (`2.0003%` non-UPI effective rate, `0%` UPI), **`₹2,976.59`** variable cost, **`₹52,27,975.14`** contribution (`0.7675%` contribution margin), and **`-₹1,839.03`** UPI contribution.
   * Simulated Q1 promo cohort (`1,097` merchants, `0%` fee) generated `₹27.75 Cr` GTV (`+40.73%` vs. baseline) with a promo-only loss of **`-₹1,88,576.94`** (3-month fixed cost) or **`-₹95,555.64`** (pro-rated fixed cost), while blended segment profit stayed positive at **`₹47,88,408.30`**.
   * Kaplan-Meier survival at 180 days: **`99.00%`** (promo) vs. **`88.26%`** (non-promo), $p = 1.11 \times 10^{-16}$.
   * Daily-normalized Q1 (`0%`) $\to$ Q2 (`2%`) price-shock Difference-in-Differences: **`-9.6%`** net drop in daily non-UPI GTV.
   * Competitive response (H4): **`34.28%`** of all promo sign-ups named Cashfree (`40.69%` of non-NULL, `78.33%` of named competitors).
2. **Commercial Assumptions (Explicit Inputs to the analysis):**
   * Acquisition uplift scales linearly with non-UPI discount depth from `0%` (at `2.0%` rate) to `40.73%` (at `0.0%` rate).
   * Competitor matching erodes incremental volume capture by up to `70%` at `100%` matching.
   * UPI flat platform fee (`₹2.00`/tx) applies to **`60%` eligible UPI transactions** (excluding micro-payments/ineligible flows) with **`₹0.10`/tx** associated platform ops cost.
   * Post-promo retention of `90%` over 3 months at the normal `2.0%` non-UPI rate.
3. **Model Outputs (Mathematical Results from the analysis):**
   * All contribution, rate-floor, break-even volume, and downside numbers below follow directly from the the analysis model (`notebooks/05_Scenario_Modeling_and_Sensitivity.ipynb`).

---

## 1. Executive Recommendation

**Decision:** **Run with conditions** — launch a limited-time promotional rate of **`1.00%` on non-UPI transactions** (50% off standard `2.00%`) for **new small-segment merchants (`freelancer`, `small_business`, `startup`)** for **2 months**, subject to a strict **minimum sustainable rate floor** per segment:
* **Freelancers:** Minimum **`0.7560%`** (`0.7473%` with `₹2` UPI flat fee @ 60% eligibility)
* **Small Businesses:** Minimum **`0.1584%`** (`0.1531%` with `₹2` UPI flat fee)
* **Startups:** Minimum **`0.0569%`** (`0.0517%` with `₹2` UPI flat fee)

**Key Condition:** Apply the promotional rate **strictly to newly acquired merchants** (not existing non-promo merchants), cap duration at **2 months initially** (extendable to 3 months only if pre-set gates pass), and validate UPI flat-fee eligibility before counting UPI platform-fee revenue toward subsidy recovery.

---

## 2. Economic Rationale

* **Expected Incremental Contribution:** Under the recommended 2-month scenario (`1.00%` non-UPI rate, `25%` competitor matching, `₹2` UPI flat fee on `60%` eligible tx), Razorpay generates **`+₹3,03,485.88`** in incremental contribution during the promo period (`₹7,63,11,297.07` incremental processed volume) and **`₹48,56,163.34`** in total contribution including 3-month post-promo retention (`₹245.54` contribution per transaction).
* **Why `1.00%` Beats `0.00%` (Cashfree Match):** In the 3-month `0%` matching-free test (`C4_Deep Cut`), matching `0%` yields **`-₹1,212.37`** in incremental promo-period contribution (`₹187.43`/tx), forcing Razorpay to rely 100% on post-promo retention (`₹25,87,165.44`) to recover the subsidy. By contrast, `1.00%` (`C3_Medium Cut`) **maximizes in-promo incremental contribution at `+₹5,32,035.38`** (`₹241.49`/tx) while still capturing `₹13,87,47,812.85` in incremental volume.
* **Minimum Sustainable Rate vs. Commercial Optimum:** The zero-loss rate floor (`0.0569%–0.7560%` depending on segment) prevents processing at an actual loss, whereas **`1.00%`** is the **commercially optimal promotional rate** that keeps promo-period contribution strongly positive even under competitor matching.
* **Impact of UPI Flat Platform Fee:** Adding a `₹2.00` flat fee on `60%` eligible UPI transactions adds **`+₹19,741.48`** in net UPI contribution across the 3 small segments (`₹1,399.92` freelancer, `₹6,314.46` small business, `₹12,027.00` startup), lowering segment rate floors by `0.5–0.9 bps` (`0.005%–0.009%`).
* **Break-Even Volume:** If a `1.00%` rate were ever applied across the *entire* existing 3-month baseline (`₹68.12 Cr`), Razorpay would need **`₹68.22 Cr`** (`+100.1%`) in incremental volume (`₹45.48 Cr` over 2 months) just to hold contribution flat—confirming why the promo **must be restricted to new sign-ups only**.

---

## 3. Trade-Offs and Risks

| Decision | Benefit | Risk |
| :--- | :--- | :--- |
| **`1.00%` promo rate (vs. `0.00%`)** | Protects contribution per tx (`₹241–₹245`/tx vs. `₹187`/tx) and stays positive during promo | Acquires roughly half the incremental volume of a `0%` offer (`₹13.87 Cr` vs. `₹27.75 Cr` over 3m) |
| **2-month initial duration** | Limits margin exposure (`₹3.84 Cr` baseline window) while testing real cohort retention | Shorter window may capture fewer late-deciding startups than a 3-month window |
| **Competitor matching (`25%`–`100%`)** | `1.00%` remains contribution-positive even at `100%` matching (`+₹1.06 lakh` over 2m) | Full competitor matching cuts incremental volume by `70%` (`₹9.25 Cr` → `₹2.77 Cr` over 2m) |
| **UPI flat platform fee (`₹2` @ 60% elig.)** | Recognizes non-zero UPI platform economics (`+₹19.7k` net UPI contribution) | Revenue is overstated if actual commercial eligibility is `<60%` or ops cost exceeds `₹0.10`/tx |
| **Post-promo rate step-up (`1% → 2%`)** | Unlocks `₹10.67 lakh`–`₹12.94 lakh` in post-promo retained contribution | Daily non-UPI GTV drops **`-9.6%` (DiD)** when pricing steps up to `2%` |

---

## 4. Impact Assessment (Recommended Rate vs. Rate Below vs. Downside)

| Scenario | Rate | Duration | Comp. Match | UPI Flat Fee | Promo Inc. Contribution | Total Contribution (incl. Post-Promo) | Contrib / Tx |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **Recommended (`REC_Medium Cut`)** | `1.00%` | `2m` | `25%` | `₹2` (60%) | **`+₹3,03,485.88`** | **`₹48,56,163.34`** | `₹245.54` |
| **3m Medium Cut (`C3`, 0% match)** | `1.00%` | `3m` | `0%` | `₹0` | **`+₹5,32,035.38`** | **`₹70,53,781.06`** | `₹241.49` |
| **Rate Immediately Below (`0.50%`, 3m, 0% match)** | `0.50%` | `3m` | `0%` | `₹0` | **`+₹3,99,000.00`** | **`₹75,67,000.00`** | Lower margin |
| **Deep Cut (`C4`, 3m, 0% match)** | `0.00%` | `3m` | `0%` | `₹0` | **`-₹1,212.37`** | **`₹78,13,928.22`** | `₹187.43` |
| **Matching Downside (`DOWNSIDE_Medium Cut`)** | `1.00%` | `2m` | `100%` | `₹0` | **`+₹1,06,407.08`** | **`₹39,79,855.00`** | `₹256.22` |

* **Why `1.00%` beats `0.50%` and `0.00%`:** Dropping from `1.00%` to `0.50%` sacrifices **`₹1.33 lakh`** (`-25%`) of in-promo contribution in exchange for unverified post-promo volume. Dropping to `0.00%` turns in-promo incremental contribution negative (`-₹1,212.37`).
* **Downside Resilience:** Even under `100%` competitor matching and `₹0` UPI flat-fee revenue (`DOWNSIDE_Medium Cut`), the 2-month `1.00%` offer still delivers **`+₹1,06,407.08`** in incremental contribution.

---

## 5. Success, Warning, and Failure Criteria

*(All thresholds are derived directly from the the analysis model outputs and the analysis/12 empirical baselines.)*

* **Success Criteria (Continue / Extend to 3 Months):**
  * 2-month incremental contribution reaches or exceeds **`+₹3,03,486`** (recommended scenario target) and stays above the **`+₹1,06,407`** downside floor.
  * Incremental processed volume reaches at least **`₹7.63 Cr`** over 2 months (`25%` matching scenario) with Cashfree-considering share $\ge 34.28\%$ (observed H4 baseline).
  * Post-promo 90-day survival remains $\ge 94.70\%$ (non-promo KM baseline) and daily non-UPI GTV drop at step-up does not exceed **`-9.6%` DiD**.
* **Warning Criteria (Hold Extension & Audit):**
  * Processed volume grows (`\ge ₹2.77 Cr` over 2m) but contribution falls between **`₹1,06,407`** and **`₹3,03,486`** due to competitor matching (`>50%`).
  * Eligible UPI platform-fee realization falls below the modeled **`60%`** eligibility assumption.
* **Failure Criteria (Stop or Revise Immediately):**
  * Incremental contribution turns **negative (`< ₹0`)** or segment rate falls below **`0.7560%` (freelancers) / `0.1584%` (small business) / `0.0569%` (startups)**.
  * Incremental volume falls below **`₹2.77 Cr`** over 2 months (below the `100%` matching downside).
  * Post-promo 180-day survival drops below the **`88.26%`** non-promo Kaplan-Meier benchmark.

---

## 6. Rollout and Monitoring Plan

1. **Controlled 2-Month Launch:** Roll out the `1.00%` non-UPI promotional rate exclusively to **new** `freelancer`, `small_business`, and `startup` sign-ups (enforcing the `0.75%` freelancer / `0.16%` SMB-startup floors).
2. **Weekly Monitoring:** Track incremental sign-ups, `considered_competitor` (Cashfree share), UPI vs. non-UPI mix, eligible UPI flat-fee realization, and contribution per transaction against the analysis benchmarks.
3. **60-Day Gate Review:** Compare actual 2-month incremental contribution against **`+₹3,03,486`** (success) and **`+₹1,06,407`** (downside).
4. **Conditional Extension:** Extend to Month 3 only if contribution, Cashfree capture, and early retention meet Success Criteria.
5. **Kill / Revise Trigger:** Immediately revert to standard `2.00%` pricing or raise the freelancer floor if Failure Criteria are triggered.
