# Decision & Assumption Log — Razorpay Pricing Strategy Case Study

**Project Scope:** the analysis (Strategy, Research, KPI/Metric Trees, Hypotheses, Data Design, SQL Analysis, Python Survival & Elasticity Analysis)  
**Dataset:** Simulated (`3,000` merchants, `213,958` transactions, Jan 2025 – June 2026) paired with publicly researched pricing/competitor context.  
**Purpose:** Track every major analytical decision, the reasoning behind it, and explicit challenges to our own assumptions.

---

## the analysis: Strategy, Research & Data Design Decisions (From Project Record)

### the analysis: Business Understanding
* **Decision:** Frame volume discounts around **economies of scale** and **LTV vs. margin per transaction**, rather than flat pricing (e.g., flat 1.5% for everyone).
* **Why:** High-volume merchants generate far more absolute revenue (`₹1 crore × 1.6% = ₹1,60,000` vs. `₹50,000 × 2% = ₹1,000`), and fixed infrastructure/fraud/compliance costs spread across more transactions.
* **Assumption Challenged:** *“Why not flat 1.5% for everyone?”* Flat pricing is simpler, but Razorpay would give up margin on small merchants already paying 2% and over-discount large merchants who would accept 1.75%. *What would change our mind:* evidence that pricing complexity causes small-merchant drop-off or negotiation overhead exceeds margin gains.

### the analysis: Company Research
* **Decision:** Conclude that Razorpay has cash reserves for small strategic investments (e.g., Kily), **not** proven operational profitability.
* **Why:** Total funding of `$816.6M` across 10 rounds (2015–2022) shifted from growth VCs (Tiger Global) to patient/strategic capital (GIC, Mastercard). No funding since 2022 + ongoing investments ≠ operating profit.
* **Assumption Challenged:** Initial assumption that *“no raise since 2022 + investing = profitable.”* Challenged because cash reserves from past raises are not operating profit; profitability requires financial disclosures.

### the analysis: Industry Research
* **Decision:** Treat **UPI zero-MDR** (2020 mandate) as a structural threat to percentage-based transaction revenue and focus on **platform/service fees** + **revenue diversification** (lending, payroll, subscriptions).
* **Why:** Razorpay cannot push customers from UPI to cards because the *end consumer* chooses the payment method at checkout.
* **Assumption Challenged:** Initially assumed Razorpay could nudge users toward cards; rejected after recognizing Razorpay does not control checkout method selection.

### the analysis: Competitor Analysis
* **Decision:** Treat **Cashfree** (1.95% standard, 0% festive promo through 31 March 2027) and **PayU** (2% domestic) as real domestic competitors; exclude **Stripe** and **PayPal**.
* **Why:** Stripe India lacks UPI/local rails and PayPal India serves cross-border only. Public reviews show mixed reliability for both Razorpay and Cashfree—neither has a clear trust moat to block a price war.
* **Assumption Challenged:** Initially assumed Razorpay’s reliability/brand trust protects it from Cashfree’s 0% promo. Public review evidence showed real pain points on both sides, making the 0% promo a genuine threat.

### the analysis: Customer Research & Problem Definition
* **Decision:** Defend the small-merchant/startup segment with a **rate-floor-constrained limited-time promo**, rather than ceding small merchants to Cashfree.
* **Why:** Small merchants are low margin today, but they are the **future enterprise pipeline** with high integration switching costs.
* **Assumption Challenged:** Initial instinct was *“let Cashfree have small merchants and focus on enterprise.”* Reversed after asking: *where do enterprise customers come from?*

### the analysis: KPI Tree, Metric Tree & Hypotheses
* **Decision:** Structure profit as `Profit = (Volume × Fee Rate) − (Fixed Cost Share + Variable Cost × Volume)` and test five falsifiable hypotheses:
  * **H1 (Acquisition):** ~2× monthly sign-ups during promo.
  * **H2 (Retention):** ~80% 30-day retention vs. pre-promo baseline (direction flipped from an initial erroneous "half retention" draft).
  * **H3 (Segment Profitability):** Small-merchant segment remains net profitable overall during promo.
  * **H4 (Competitive Response):** $\ge 40\%$ of promo sign-ups report considering Cashfree (placeholder benchmark).
  * **H5 (Referrals):** Promo merchants refer $\ge 1$ merchant within 6 months at a higher rate than pre-promo merchants.

### the analysis: Data Design
* **Decision:** Use two normalized tables (`merchants` and `transactions`) with **fixed cost per merchant** in `merchants` and **variable cost per transaction** in `transactions`, and derive 6-month referrals via a **self-join on `signup_date`**.
* **Assumption Challenged:** First draft had no cost columns and assumed `referred_by_merchant_id` alone captured referral timing. Fixed both before querying.

---

*Updates for the analysis (SQL) and the analysis (Python) will be appended below as each phase is executed and verified.*

---

## the analysis: SQL Analysis Decisions & Self-Challenges

### 11.1 H1 — Acquisition Uplift & Seasonality
* **Result:** Small-segment sign-ups rose from **122.75/month** (`1,473` over 12 months in 2025) to **365.67/month** (`1,097` over 3 months in Q1 2026) — a **2.98× uplift**. Jan–Mar 2025 showed `131`, `107`, `117` sign-ups (no Q1 spike).
* **Decision:** Accept H1 in the simulated environment, while explicitly flagging that both the uplift and flat 2025 seasonality were built into the data generator.

### 11.2 H2 — Retention & Churn-Timing Fix
* **Result:** Fixed the Section 7.2 churn-timing bug by filtering strictly to the **317 churned merchants** (`306` non-promo, `11` promo with >90 days inactivity as of `2026-06-30`) rather than summing all `3,000` merchants. Among churned promo merchants, all `11` had `0–90` days active tenure before going silent (average `60.2` days; inactivity gap `106.5` days), whereas churned non-promo merchants averaged `145.7` days active tenure (`245.7` days inactivity gap).
* **Decision:** Reject fixed-window SQL comparisons as inconclusive due to **right-censoring** and escalate to **Kaplan-Meier survival analysis** in the analysis.
* **Assumption Challenged:** Do not cite `106.5 vs. 245.7 days` as "time-to-churn"—it is inactivity as of `2026-06-30`, capped by promo merchant age.

### 11.3 H3 — Promo-Only vs. Non-Promo Split & Rate Floor
* **Result:** Verified both rows of the promo-window split:
  * **Non-promo (`1,473` merchants, `19,816` tx):** Revenue `₹52,30,951.73`, 3-mo Fixed Cost `₹2,50,989.90`, Variable Cost `₹2,976.59` → **Profit `₹49,76,985.24`**.
  * **Promo (`1,097` merchants, `8,175` tx):** Revenue `₹0.00`, 3-mo Fixed Cost `₹1,87,345.32`, Variable Cost `₹1,231.62` → **Loss `-₹1,88,576.94`**.
  * **Blended Segment Profit:** **`₹47,88,408.30`** (confirms H3: segment remains strongly profitable overall).
* **Assumption Challenged (Fixed Cost Approximation):** Charging every promo merchant 3 full months of fixed cost overstates cost for Feb/Mar joiners. Pro-rating fixed costs by actual days in Q1 (`MAX(signup_date, '2026-01-01')` to `'2026-04-01'`) cuts promo fixed cost from `₹1,87,345.32` to **`₹94,324.02`**, reducing the promo-only loss to **`-₹95,555.64`**. (Note: an initial un-clamped pro-ration bug accidentally charged 2025 joiners for 2025 months—caught and fixed by clamping to `2026-01-01`.)
* **Preliminary Rate Floor (Q1 2026 Promo Cohort):** `0.0680%` across all GTV, or **`0.1789%`** across non-UPI GTV (since UPI is 0% in the dataset).

### 11.4 H4 — Competitive Response (Denominator Challenge)
* **Result:** Out of `1,097` promo sign-ups, `376` named **Cashfree**, `104` named **PayU**, `444` chose **No Response**, and `173` were **NULL**.
* **Decision & Assumption Challenged:** Whether H4 ($\ge 40\%$) passes depends entirely on the denominator:
  * All promo sign-ups (`376 / 1,097`) = **`34.28%`** (Fails `< 40%`).
  * Non-NULL responses (`376 / 924`) = **`40.69%`** (Barely passes).
  * Named a specific competitor (`376 / 480`) = **`78.33%`** (Strongly passes).
  * **Decision:** Report all three transparently rather than cherry-picking; `34.28%` overall suggests meaningful organic/non-Cashfree sign-ups, reinforcing the need for a targeted promo or A/B test.

### 11.5 H5 — 6-Month Referral Rate (Self-Join)
* **Result:** Non-promo referral rate within 6 months is **`13.03%`** (`192 / 1,473`), vs. promo **`2.64%`** (`29 / 1,097`). Even within a 90-day window, non-promo is `8.08%` vs. promo `2.64%`.
* **Decision & Assumption Challenged:** **H5 is NOT supported** on this dataset—*however*, `MAX(signup_date)` in `merchants` is `2026-03-31`, meaning Feb/Mar 2026 promo joiners had 0–60 days for referred friends to appear in the table. Like H2, H5 suffers from **observation-window truncation**.

---

## the analysis: Python Analysis Decisions & Self-Challenges

### 12.1 Kaplan-Meier Survival Analysis (Solving H2)
* **Decision:** Implemented Kaplan-Meier survival curves with Greenwood 95% CIs and a Log-Rank test (`scipy.stats.chi2`) using `duration = last_tx - signup_date` for churned merchants (`>90d` inactive at `2026-06-30`) and `2026-06-30 - signup_date` for censored merchants.
* **Result:** Log-rank $\chi^2 = 69.681$, $p = 1.11 \times 10^{-16}$. At equal horizons:
  * **90 days:** Non-promo `94.70%` vs. Promo `99.00%`
  * **120 days:** Non-promo `92.19%` vs. Promo `99.00%`
  * **150 days:** Non-promo `90.22%` vs. Promo `99.00%`
  * **180 days:** Non-promo `88.26%` vs. Promo `99.00%`
* **Assumption Challenged:** Even though Kaplan-Meier properly handles right-censoring up to ~180 days, two caveats remain: (1) lower churn for promo merchants was planted in the simulation, and (2) **post-promo churn** (after the 0% rate ended on `2026-04-01`) only has 90 days of observation (`Apr–Jun 2026`), so long-term post-promo stickiness still needs the analysis/15 follow-up.

### 12.2 Price Elasticity & Exposure-Time Normalization
* **Decision:** Tested the `2026-04-01` price jump (promo merchants moving from `0%` to `2%` on non-UPI transactions) using Q1 vs. Q2 2026 in a Difference-in-Differences (DiD) setup against non-promo small merchants.
* **Assumption Challenged (Onboarding Ramp Illusion):** Raw quarterly `avg_non_upi_gtv` for promo merchants appeared to *increase* from `₹1,06,488` (0% fee) to `₹1,61,465` (2% fee)—which would falsely imply positive price elasticity! Normalizing by **active days in Q1** (`MAX(signup_date, '2026-01-01')` to `'2026-04-01'`) reversed the conclusion:
  * Promo daily non-UPI GTV dropped **`-27.2%`** (`₹2,438.02/day` $\to$ `₹1,774.34/day`).
  * Non-promo control dropped **`-17.6%`** (`₹2,245.49/day` $\to$ `₹1,850.04/day`).
  * **Net DiD price-shock impact:** **`-9.6%`** in daily non-UPI GTV (and a similar drop in daily non-UPI tx frequency) when the fee rose from 0% to 2%.

### 12.3 Segment-Level Rate Floors (Answering the Core Question)
* **Result (Q1 2026 all small-segment merchants, 3-month fixed cost + variable cost):**
  * **Freelancer (`774` active):** `62.53%` UPI tx share; rate floor = **`0.6490%`** on non-UPI GTV (`0.2601%` on all GTV).
  * **Small Business (`942` active):** `62.21%` UPI tx share; rate floor = **`0.1415%`** on non-UPI GTV (`0.0542%` on all GTV).
  * **Startup (`568` active):** `61.61%` UPI tx share; rate floor = **`0.0526%`** on non-UPI GTV (`0.0201%` on all GTV).
* **Decision:** Because UPI accounts for **~62%** of transactions at `0%` fee in the dataset, **freelancers** require a noticeably higher non-UPI rate floor (`~0.65%`) than startups (`~0.05%`) to avoid operating at a loss. the analysis must model a realistic **UPI flat platform fee** to refine these floors.

---

## the analysis: Scenario Modeling Decisions & Self-Challenges

* **Single Frozen Baseline:** Froze Q1 2026 non-promo small-segment economics (`₹68,12,06,336.34` processed volume, `₹52,30,951.73` revenue, `₹2,976.59` variable cost, `₹52,27,975.14` contribution, `0.7675%` margin, `₹0` UPI revenue, `-₹1,839.03` UPI contribution) so UPI flat-fee assumptions never distort the historical baseline.
* **UPI Flat Platform Fee (`R_UPI = V_UPI * r_UPI + N_eligible * f_UPI`):** Modeled `₹2.00` flat fee on **`60%` eligible UPI transactions** (not 100%) with an explicit `₹0.10/tx` ops cost separated from gateway variable cost.
* **Bug Caught & Fixed During Build:** An initial segment rate-floor query joined `merchants` to `transactions` before summing `fixed_cost_share_monthly * 3.0`, which inflated fixed costs by transaction count (`₹35.93 lakh` for startups instead of `₹1.29 lakh`). Fixed with separate CTEs (`m_seg` and `t_seg`), matching the analysis's exact `₹4,38,335.22` total fixed cost to the paisa.
* **Commercial Optimum vs. Rate Floor:** Zero-loss rate floors are **`0.7560%` (freelancers)**, **`0.1584%` (small business)**, and **`0.0569%` (startups)** (or `0.7473% / 0.1531% / 0.0517%` with `₹2` UPI flat fee). However, **`1.00%` non-UPI** maximizes in-promo incremental contribution (`+₹5.32 lakh` over 3m, `0%` match), whereas `0.00%` turns in-promo incremental contribution negative (`-₹1,212.37`).

## the analysis: Business Recommendation Decisions & Self-Challenges

* **Decision:** **Run with conditions** — `1.00%` non-UPI promo rate for **new** small-segment merchants for **2 months** (extendable to 3m only if gates pass), enforcing the segment rate floors above.
* **Self-Challenge:** Restricted the promo strictly to **new sign-ups** because applying `1.00%` across the existing `₹68.12 Cr` baseline would require **`₹68.22 Cr` (`+100.1%`)** in incremental volume just to break even.

---

## the analysis: A/B Test Design & Validation Decisions & Self-Challenges

* **Merchant-Level Stratified Randomization:** Randomized at `merchant_id` (not transaction level) stratified by `segment` and `pre_gtv_quartile` across `1,473` eligible merchants (`|SMD| < 0.04` on all covariates).
* **Power & Duration Separation:** Historical 2-month net contribution has $\mu = ₹2,271.05$, $\sigma = ₹3,291.99$. At `80%` power and $\alpha = 0.05$, MDE `₹500` requires `681/group` (`1,362` total — feasible); max achievable MDE at `736/group` is **`₹480.77`**. Total duration (`19.92 weeks`) explicitly separates `11.35w` recruitment (`150/wk`, `80%` activation) from `8.57w` observation.
* **Simulated Validation Result (`STOP` on Existing Base):** Even with **`+48.67%` volume lift** and **`+4.36 pp` retention boost**, primary contribution fell **`-₹608.42`** (Welch) / **`-₹651.90`** (CUPED, $\theta = 0.7696$, $p = 1.32 \times 10^{-13}$), triggering **`STOP`**. This directly proves the analysis/14's core insight: a 50% cut requires `+100.1%` volume to break even on existing merchants, so the promo **must be restricted to new sign-ups only**.
