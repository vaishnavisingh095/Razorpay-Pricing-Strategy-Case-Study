# Razorpay Payment Gateway Pricing Strategy
## Executive Pricing Recommendation

**Project Author:** Vaishnavi Singh (Product Analyst Case Study)  
**Report Date:** December 6, 2026  
**Designation:** *Self-Directed Portfolio Case Study — Simulated Merchant & Transaction Data (Not an Official Razorpay Document)*

---

## 1. Executive Summary

* **Business Problem:** Competitor Cashfree is running a 0% promotional fee for new small merchants (through March 2027). Small merchants (`freelancer`, `small_business`, `startup`) generate low short-term margins but form Razorpay's future enterprise pipeline. Razorpay must decide whether to launch a limited-time promotional rate—and what rate floor prevents processing at an actual loss.
* **Key Analytical Findings:**
  * **Baseline Economics:** Over Q1 2026, active non-promo small-segment merchants (`1,294`) processed **`₹68.12 Cr`** (`19,816` tx), generating **`₹52,30,951.73`** revenue, **`₹2,976.59`** variable cost, and **`₹52,27,975.14`** contribution (`0.7675%` margin). UPI (`61.77%` of tx) earned `₹0` revenue (`-₹1,839.03` contribution).
  * **Acquisition & Retention:** Simulated Q1 2026 `0%` promo drove a **2.98× sign-up uplift** (`122.8 → 365.7/mo`, with flat Jan–Mar 2025 seasonality) and **`99.00%` vs `88.26%`** 180-day Kaplan-Meier survival ($p = 6.97 \times 10^{-17}$), though promo-only Q1 profit was negative (`-₹1,88,576.94` / `-₹95,555.64` pro-rated).
  * **Scenario Modeling:** Matching `0%` (`C4`) yields **`-₹1,212.37`** in-promo incremental contribution. A **`1.00%` non-UPI rate** (`C3`) maximizes in-promo incremental contribution at **`+₹5,32,035.38`** (`3m`, `0%` match).
  * **A/B Test Validation:** Applying a `1.00%` cut to *existing* merchants (`n = 1,473`) increased volume **`+48.67%`** but reduced contribution by **`-₹651.90/merchant` (CUPED)** (`STOP`), because a 50% rate cut on existing revenue requires **`+100.1%`** incremental volume just to break even.
* **Final Decision & Recommendation:** **Run with conditions** — launch a **`1.00%` non-UPI promotional rate** exclusively for **new** small-segment sign-ups for **2 months**, enforcing segment-level zero-loss rate floors of **`0.7560%` (freelancers)**, **`0.1584%` (small businesses)**, and **`0.0569%` (startups)** (`0.7473% / 0.1531% / 0.0517%` if a `₹2` UPI flat fee applies at `60%` eligibility). Expected 2-month incremental contribution is **`+₹3,03,485.88`** (`+₹1,06,407.08` under 100% competitor-matching downside).

---

## 2. Business Context and Problem Definition

* **Industry Context (Publicly Researched):** Razorpay charges ~`2.0% + 18% GST` on standard domestic non-UPI rails, ~`3.0% + GST` on premium/international cards, and `1.5%–1.75%` negotiated rates for high-volume enterprise accounts. RBI's 2020 **zero-MDR UPI mandate** prevents percentage-based transaction fees on UPI, shifting focus toward platform/convenience fees and non-transaction revenue.
* **Strategic Dilemma:** Small merchants are price-sensitive (`61.77%` UPI tx share in our dataset), but high integration switching costs mean winning them early secures future enterprise volume.
* **Core Question:** Should Razorpay introduce a limited-time promotional rate for small merchants and startups to counter Cashfree's 0% offer, and what rate floor keeps Razorpay from operating at an actual loss?

---

## 3. Data and Methodology

* **Dataset:** Synthetic SQLite database (`data/razorpay_case_study.db`) containing **`3,000` merchants** (`2,570` in small segments: `902` freelancer, `1,054` small_business, `614` startup) and **`213,958` transactions** across 18 months (`2025-01-01` to `2026-06-30`; Q1 2026 promo window `2026-01-01` to `2026-03-31`).
* **Pipeline:**
  * **SQL (`02_SQL_Hypothesis_Testing_H1_H5.ipynb`):** Tested H1–H5, fixed the churn-timing bucket filter (`317` churned merchants only), and computed promo-only vs. non-promo economics.
  * **Python (`03–06` notebooks):** Implemented Kaplan-Meier survival + Log-Rank test (resolving H2 right-censoring), daily-normalized Q1→Q2 Difference-in-Differences price elasticity, 4-dimension scenario modeling, and stratified merchant-level A/B testing with CUPED.
* **Key Limitations:** Simulated data with planted acquisition/retention effects; UPI flat fees absent in raw data (modeled in the analysis); 180-day follow-up cap on Q1 2026 promo cohorts.

---

## 4. Baseline Business Economics (Frozen Q1 2026)

| Payment Method | Transactions | Processed Volume (INR) | Revenue (INR) | Variable Cost (INR) | Contribution (INR) |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **UPI** | `12,241` | `₹41,96,96,725.02` | `₹0.00` | `₹1,839.03` | **`-₹1,839.03`** |
| **Card** | `3,916` | `₹13,49,93,209.26` | `₹27,02,853.33` | `₹590.02` | **`₹27,02,263.31`** |
| **Netbanking** | `1,623` | `₹5,71,76,974.26` | `₹11,44,142.74` | `₹243.65` | **`₹11,43,899.10`** |
| **Wallet** | `1,218` | `₹4,12,89,905.16` | `₹8,24,099.80` | `₹182.47` | **`₹8,23,917.33`** |
| **International Card** | `425` | `₹1,45,03,694.21` | `₹2,89,724.46` | `₹62.85` | **`₹2,89,661.61`** |
| **EMI** | `393` | `₹1,35,45,828.43` | `₹2,70,131.40` | `₹58.57` | **`₹2,70,072.83`** |
| **Total Baseline** | **`19,816`** | **`₹68,12,06,336.34`** | **`₹52,30,951.73`** | **`₹2,976.59`** | **`₹52,27,975.14`** |

* **Contribution Margin:** **`0.7675%`** of processed volume (`2.0003%` effective non-UPI rate).

---

## 5. Competitive Pricing Analysis

* **Domestic Rivals (Researched):** **Cashfree** (`1.95%` standard; `0%` new-merchant promo through March 2027) and **PayU** (`2.0%` domestic, `3.0%` international). Stripe India (no UPI/local rails) and PayPal India (cross-border only) are not domestic rivals.
* **Reliability & Threat:** Public reviews show mixed pain points for both Razorpay and Cashfree—meaning reliability alone cannot block a price attack. In our simulated H4 survey, **`34.28%`** of all promo sign-ups (`78.33%` of those naming a competitor) cited Cashfree.

---

## 6. Promotional Scenario Analysis

| Scenario | Rate | Duration | Comp. Match | UPI Flat Fee | Promo Inc. Contribution | Total Contrib (incl. Post-Promo) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| `C1_Baseline` | `2.0%` | `3m` | `0%` | `₹0` | `₹309.13` | `₹52,28,659.91` |
| `C2_Shallow Cut` | `1.5%` | `3m` | `0%` | `₹0` | `+₹3,99,294.00` | `₹62,74,342.23` |
| **`C3_Medium Cut`** | **`1.0%`** | `3m` | `0%` | `₹0` | **`+₹5,32,035.38`** | `₹70,53,781.06` |
| `C4_Deep Cut` | `0.0%` | `3m` | `0%` | `₹0` | `-₹1,212.37` | `₹78,13,928.22` |
| **`REC_Medium Cut`** | **`1.0%`** | **`2m`** | **`25%`** | **`₹2` (60%)** | **`+₹3,03,485.88`** | **`₹48,56,163.34`** |
| **`DOWNSIDE_Medium Cut`** | **`1.0%`** | **`2m`** | **`100%`** | **`₹0`** | **`+₹1,06,407.08`** | **`₹39,79,855.00`** |

* **UPI Flat Platform Fee Impact:** Applying `₹2.00` on `60%` eligible UPI transactions (`₹0.10/tx` ops cost) adds **`+₹19,741.48`** net UPI contribution across the 3 small segments.

---

## 7. Rate Floor and Break-Even Economics

$$r_{\min} = \frac{\text{Variable Costs} + \text{Allocated Fixed Costs} - \text{Net UPI Flat Fee Revenue}}{\text{Non-UPI Volume}}$$

| Segment | Non-UPI GTV (3m) | Total Cost (Var + Fixed) | Net UPI Flat Contrib (`₹2` @ 60%) | Rate Floor (No UPI Fee) | Rate Floor (With UPI Fee) |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **Freelancer** | `₹1,60,95,557` | `₹1,21,683.56` | `₹1,399.92` | **`0.7560%`** | **`0.7473%`** |
| **Small Business** | `₹11,95,26,191` | `₹1,89,356.83` | `₹6,314.46` | **`0.1584%`** | **`0.1531%`** |
| **Startup** | `₹23,13,10,665` | `₹1,31,503.05` | `₹12,027.00` | **`0.0569%`** | **`0.0517%`** |

* **Break-Even Volume Warning:** If a `1.00%` rate were applied to the *existing* 3-month baseline (`₹68.12 Cr`), Razorpay would need **`₹68.22 Cr` (`+100.1%`)** in incremental volume just to break even.

---

## 8. A/B Testing and Validation Strategy

* **Design:** Merchant-level 50/50 stratified RCT (`segment` × `pre_gtv_quartile`) across `1,473` eligible merchants (`2m` window, `19.92w` total duration including `11.35w` recruitment). Power: `80%`, $\alpha = 0.05$, $\sigma = ₹3,291.99$, feasible MDE `₹500` (`681/group`).
* **Simulated Validation (Applied to Existing Base):** Volume rose **`+48.67%`** ($p = 1.91 \times 10^{-7}$) and retention rose **`+4.36 pp`** ($p = 0.0032$), **but net contribution dropped `-₹651.90/merchant` (CUPED, $p = 1.32 \times 10^{-13}$)** → **`STOP`**. This empirically confirms the promo must target **new sign-ups only**.

---

## 9. Final Business Recommendation

* **Decision:** **Run with conditions** — offer **`1.00%` non-UPI** for **new** `freelancer`, `small_business`, and `startup` sign-ups for **2 months**, enforcing segment floors (`0.7560%` / `0.1584%` / `0.0569%`).
* **Expected Impact:** **`+₹3,03,485.88`** incremental contribution (`2m`, `25%` match, `₹2` UPI flat fee); **`+₹1,06,407.08`** even under `100%` matching downside.

---

## 10. Implementation and Monitoring Roadmap

1. **Pre-Launch:** Configure `1.00%` promo code restricted strictly to new sign-ups (`is_promo_signup = 1`) with automated floor checks.
2. **Weekly Tracking:** Monitor incremental volume, `considered_competitor` (Cashfree share), UPI eligibility realization, and contribution/tx.
3. **60-Day Gate:** Extend to Month 3 only if 2m incremental contribution $\ge ₹3,03,486$ and 90-day survival $\ge 94.70\%$; stop immediately if incremental contribution $< ₹0$ or segment rates breach floors.

---

## 11. Risks, Limitations and Assumptions

* Synthetic dataset with planted acquisition/retention effects; UPI platform-fee eligibility (`60%`) and competitor matching erosion (`70%` at `100%` match) are commercial assumptions requiring live validation; post-promo DiD shows `-9.6%` daily non-UPI GTV drop at step-up (`1% → 2%`).

---

## 12. Conclusion

Razorpay should **not** match Cashfree's `0%` rate—which destroys in-promo contribution—nor should it discount existing merchants (`STOP` in A/B validation). A **targeted 2-month `1.00%` non-UPI offer for new small-segment sign-ups** defends the future enterprise pipeline while generating **`+₹3.03 lakh`** in expected incremental contribution and remaining positive even in a `100%` matching war.

---

## Appendices
* **A. Formulas:** $R_{\text{UPI}} = V_{\text{UPI}} \cdot r_{\text{UPI}} + N_{\text{elig}} \cdot f_{\text{UPI}}$; $n = \frac{2(Z_{1-\alpha/2}+Z_{1-\beta})^2\sigma^2}{\delta^2}$; $V_{\text{inc}} = V_0(\frac{c_0}{c_1}-1)$.
* **B. Repository Files:** `outputs/` CSVs, `docs/Data_Dictionary.md`, `docs/Decision_and_Assumption_Log.md`, `reports/Source_Traceability_Matrix.md`.
