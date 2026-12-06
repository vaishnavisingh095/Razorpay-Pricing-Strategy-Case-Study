# Interview Preparation Guide — Razorpay Pricing Strategy Case Study

All 20 technical, statistical, and business-strategy concepts used in this project, structured for Data Analyst / Business Analyst / Product Analyst interviews.

---

### 1. Contribution vs. Revenue
* **Simple:** Revenue is top-line fees collected; contribution is what remains after subtracting variable transaction costs.
* **Technical:** $\text{Contribution} = R - VC = \sum (V_i \cdot r_i) - \sum VC_i$, whereas $\text{Net Profit} = R - VC - FC$.
* **Why Used:** A 0% promo can grow processed volume (`₹27.75 Cr`) while yielding negative contribution (`-₹1,231.62` variable cost).
* **Alternatives:** Gross Margin (includes COGS/interchange), EBITDA.
* **Limitations:** Excludes allocated fixed costs unless explicitly subtracted (`C_i = R_i - VC_i - FC_i` in A/B test).
* **Follow-Up:** *"Why optimize contribution instead of GMV?"* — GMV ignores pricing and variable cost; contribution measures cash generated per transaction.

### 2. Payment Gateway Unit Economics
* **Simple:** A gateway earns a % cut on non-UPI rails (`~2%`) and `0%` on UPI, while paying per-transaction processing and shared infra costs.
* **Technical:** Baseline Q1 2026: `₹68.12 Cr` GTV → `₹52.31 L` revenue (`0.7675%` contribution margin) because `61.77%` of tx are zero-MDR UPI.
* **Why Used:** Identifies that Cards (`₹27.02 L`) subsidize UPI (`-₹1,839.03`).
* **Alternatives:** Cohort-level LTV:CAC modeling.
* **Limitations:** Synthetic dataset uses `₹0.15/tx` flat variable cost rather than percentage card interchange.
* **Follow-Up:** *"Why isn't UPI profitable at 0% MDR?"* — Variable processing (`₹0.15/tx`) and infra costs still accrue on every UPI payment.

### 3. Segment-Level Pricing Floors
* **Simple:** The lowest non-UPI fee rate where a merchant segment covers its own variable and allocated fixed costs (zero net loss).
* **Technical:** $r_{\min} = \frac{VC + FC - R_{\text{UPI,net}}}{V_{\text{non-UPI}}}$, yielding `0.7560%` (freelancer), `0.1584%` (SMB), `0.0569%` (startup).
* **Why Used:** Answers the core problem statement without guessing an arbitrary rate.
* **Alternatives:** Contribution-target floor (e.g., maintaining baseline margin).
* **Limitations:** Dataset-specific; real card interchange raises production floors.
* **Follow-Up:** *"Why is the freelancer floor 13× higher than startups?"* — Lower GTV per merchant spreads fixed monthly cost (`₹44.86`) over smaller volume.

### 4. UPI Flat-Fee Economics
* **Simple:** Charging a small flat platform fee (e.g., `₹2`) on eligible UPI transactions even when percentage MDR is `0%`.
* **Technical:** $R_{\text{UPI}} = V_{\text{UPI}} \cdot r_{\text{UPI}} + N_{\text{elig}} \cdot f_{\text{UPI}}$ (`60%` eligibility, `₹0.10/tx` ops cost → `+₹19,741.48` net 3m contribution).
* **Why Used:** Historical data set UPI to `0%`, understating platform-fee potential.
* **Alternatives:** Subscription/SaaS bundling or lending cross-sell.
* **Limitations:** `60%` eligibility is a commercial assumption, not observed in the dataset.
* **Follow-Up:** *"What if eligibility is 0%?"* — Our `DOWNSIDE_Medium Cut` proves `1.00%` still yields `+₹1,06,407` over 2m with `₹0` UPI fee.

### 5. Kaplan–Meier Survival Analysis
* **Simple:** Estimates the share of merchants still active over time while fairly handling merchants who joined too recently to observe long-term churn.
* **Technical:** $\hat{S}(t) = \prod_{t_i \le t} (1 - d_i / n_i)$ with Greenwood variance (`99.00%` promo vs. `88.26%` non-promo at 180 days).
* **Why Used:** Fixed-window SQL queries (`99% vs 84%` active at end-of-data) were biased by recency.
* **Alternatives:** Cox Proportional Hazards, parametric Weibull models.
* **Limitations:** Assumes non-informative censoring; promo retention was planted in simulation.
* **Follow-Up:** *"Why not just use a 90-day retention rate?"* — Zero churn occurred in the first 90 days in this dataset (`tenure_0_90d` only appeared after 90d+ observation).

### 6. Right-Censoring
* **Simple:** When an outcome (churn) hasn't happened yet because the observation window ended too early.
* **Technical:** Promo merchants joined Q1 2026 (`91–180d` follow-up by `2026-06-30`), capping their observable churn times (`106.5d` vs `245.7d` average inactivity).
* **Why Used:** Prevented reporting a misleading SQL retention comparison.
* **Alternatives:** Restricting to cohorts with full follow-up (discards recent joiners).
* **Limitations:** Cannot extrapolate beyond the `180d` maximum promo follow-up.
* **Follow-Up:** *"Why was `106.5 vs 245.7 days` wrong to report as time-to-churn?"* — It averaged inactivity as of `2026-06-30` among churned merchants, which is mechanically capped by cohort age.

### 7. Log-Rank Test
* **Simple:** A statistical test comparing whether two survival curves differ significantly over the entire observation window.
* **Technical:** Non-parametric $\chi^2$ test comparing observed vs. expected churn events at each event time ($\chi^2 = 69.681$, exact `scipy.stats.chi2.sf` $p = 6.97 \times 10^{-17}$).
* **Why Used:** Provides formal hypothesis testing for Kaplan–Meier curves.
* **Alternatives:** Wilcoxon (Breslow) test (weights early events more heavily).
* **Limitations:** Less powerful if survival curves cross.
* **Follow-Up:** *"Why did `1 - cdf` give `1.11e-16`?"* — IEEE-754 floating-point precision floor; `chi2.sf()` avoids catastrophic cancellation.

### 8. Difference-in-Differences (DiD)
* **Simple:** Compares how a treated group changed before vs. after an event, relative to a control group over the same calendar period.
* **Technical:** $(\bar{Y}_{\text{promo,Q2}} - \bar{Y}_{\text{promo,Q1}}) - (\bar{Y}_{\text{ctrl,Q2}} - \bar{Y}_{\text{ctrl,Q1}}) = -27.2\% - (-17.6\%) = -9.6\%$ (paired merchant $p = 0.2417$).
* **Why Used:** Separates the Q1→Q2 macro/seasonal drop (`-17.6%`) from the `0% → 2%` fee step-up.
* **Alternatives:** Synthetic control, Regression Discontinuity.
* **Limitations:** Observational only (`p = 0.2417`, parallel trends untestable)—not definitive causal elasticity.
* **Follow-Up:** *"Can we claim `0% → 2%` caused a `-9.6%` drop?"* — No; it's an observational point estimate with $p = 0.2417$ and no pre-Q1 trend for promo joiners.

### 9. Parallel-Trends Assumption
* **Simple:** Assumes treatment and control groups would have followed the same trend over time in the absence of treatment.
* **Technical:** $E[Y_{1,t}(0) - Y_{1,t-1}(0)] = E[Y_{0,t}(0) - Y_{0,t-1}(0)]$.
* **Why Used:** Required for causal DiD interpretation.
* **Alternatives:** Event-study pre-trend plots (impossible here since promo merchants have no pre-2026 data).
* **Limitations:** Untestable here because `is_promo_signup = 1` cohorts only start in `2026-01-01`.
* **Follow-Up:** *"How do you handle untestable parallel trends?"* — State it explicitly as a limitation and label the result observational.

### 10. Exposure-Time Normalization
* **Simple:** Dividing quarterly volume by the number of days a merchant was actually onboarded in that quarter.
* **Technical:** `non_upi_gtv / MAX(1, 2026-04-01 - MAX(signup_date, 2026-01-01))` in Q1 vs `91` days in Q2.
* **Why Used:** Raw quarterly averages falsely showed volume *increasing* at `2%` (`₹1.06L → ₹1.61L`) due to partial-quarter Q1 onboarding.
* **Alternatives:** Restricting to Jan 1–15 joiners only.
* **Limitations:** Assumes uniform daily activity from day 1 (ignores ramp-up curve).
* **Follow-Up:** *"What did normalization reveal?"* — It flipped the sign from apparent growth to a `-27.2%` daily drop (`-9.6%` DiD).

### 11. Merchant-Level Randomization
* **Simple:** Assigning entire merchants (not individual transactions) to Control or Treatment.
* **Technical:** Randomizing at `merchant_id` ensures consistent pricing per merchant and independent units of analysis.
* **Why Used:** Transaction-level randomization would show different fees to the same merchant and violate independence.
* **Alternatives:** Cluster/geo randomization.
* **Limitations:** Spillovers possible if merchants refer peers across arms.
* **Follow-Up:** *"Why not randomize transactions?"* — Violates SUTVA / independence and confuses merchants at checkout.

### 12. Stratification and Standardized Mean Difference (SMD)
* **Simple:** Grouping merchants by size and volume tier before 50/50 random assignment, then checking balance.
* **Technical:** Stratified by `segment` × `pre_gtv_quartile`; verified `|SMD| < 0.04` across all covariates (`0.0105` to `0.0340`).
* **Why Used:** Prevents a few large startups from skewing one arm.
* **Alternatives:** Simple random assignment + post-hoc regression.
* **Limitations:** Only balances observed strata.
* **Follow-Up:** *"Why SMD instead of t-test p-values for balance?"* — Balance is a sample property; p-values conflate imbalance with sample size.

### 13. CUPED (Controlled-experiment Using Pre-Experiment Data)
* **Simple:** Uses each merchant's pre-experiment contribution to remove predictable noise and shrink confidence intervals.
* **Technical:** $Y_{\text{CUPED}} = Y - \theta (X - \bar{X})$ where $\theta = \text{Cov}(Y, X) / \text{Var}(X) = 0.7696$, cutting SE by `45.1%` (`₹158.75 → ₹87.15`).
* **Why Used:** Merchant contribution is highly skewed (`skew = 1.86`, $\sigma = ₹3,292$).
* **Alternatives:** ANCOVA / OLS regression adjustment.
* **Limitations:** Requires pre-experiment covariate history (available for existing merchants, not brand-new sign-ups).
* **Follow-Up:** *"Does CUPED bias the treatment effect?"* — No, because $X$ is measured pre-treatment and balanced by randomization.

### 14. Statistical vs. Commercial Significance
* **Simple:** A tiny `₹5` lift can be statistically significant (`p < 0.05`) with huge sample size, yet commercially worthless.
* **Technical:** Pre-registered `GO` requires *both* `p < 0.05` AND `effect >= +₹200/merchant` (with `CI_lower > 0`).
* **Why Used:** Prevents launching unprofitable promos on pure p-value chasing.
* **Alternatives:** Equivalence / non-inferiority testing.
* **Limitations:** Requires management agreement on the commercial MDE (`₹200`) upfront.
* **Follow-Up:** *"What if `p = 0.001` but `effect = +₹15`?"* — Triggers `ITERATE` or `STOP`, not `GO`.

### 15. Scenario Modeling
* **Simple:** Freezing a historical baseline and systematically varying one commercial lever at a time (rate, duration, matching, UPI fee).
* **Technical:** 15 structured scenarios on the frozen `₹68.12 Cr` Q1 baseline (`05_Scenario_Modeling_and_Sensitivity.ipynb`).
* **Why Used:** Isolates drivers of incremental contribution before committing capital.
* **Alternatives:** Monte Carlo simulation.
* **Limitations:** Outputs are assumption-driven scenario estimates, not forecasts.
* **Follow-Up:** *"Why freeze the baseline?"* — Prevents UPI flat-fee assumptions from retroactively altering the historical benchmark.

### 16. Counterfactual Construction
* **Simple:** What would have happened without the promotion.
* **Technical:** Q1 2026 non-promo baseline (`₹52,27,975.14` contribution) serves as the counterfactual for incremental contribution.
* **Why Used:** Gross promo volume (`₹27.75 Cr`) means nothing without comparing against the no-promo counterfactual.
* **Alternatives:** Synthetic control from external market data.
* **Limitations:** Assumes no unobserved 2026 macro shocks differentially hitting promo sign-ups.
* **Follow-Up:** *"How do you avoid paying a promo to organic joiners?"* — Track `considered_competitor` at signup (H4) and run an acquisition A/B test.

### 17. Why the Promotion Should Target New Merchants
* **Simple:** New sign-ups bring net-new contribution (`+₹3.03 L` over 2m), whereas discounting existing merchants cannibalizes existing `2%` revenue.
* **Technical:** New-cohort `1.00%` promo adds positive incremental margin; existing-base discounting requires `+100.1%` volume just to break even.
* **Why Used:** Core operational condition of the Phase 14 recommendation.
* **Alternatives:** Targeted win-back offers only for churned merchants.
* **Limitations:** Requires strict eligibility enforcement at onboarding.
* **Follow-Up:** *"Won't existing merchants complain?"* — Frame as a time-bound welcome/onboarding offer for new merchants (standard industry practice, like Cashfree's offer).

### 18. Why Existing Merchants Receive a `STOP` Recommendation
* **Simple:** In the simulated RCT on `1,473` existing merchants, volume rose `+48.67%` but contribution fell `-₹651.90/merchant`.
* **Technical:** `1 - 0.50` price cut requires `V_0 (2%/1% - 1) = +100%` volume lift to break even; `+48.67%` falls short by half (`p = 1.32e-13`).
* **Why Used:** Demonstrates that volume growth ≠ profit growth.
* **Alternatives:** Volume-tiered rebates above historical baseline (rewarding only incremental GMV).
* **Limitations:** Simulated experiment outcome (`seed=123`).
* **Follow-Up:** *"How could you discount existing merchants safely?"* — Only discount *incremental* GMV above their trailing 3-month baseline.

### 19. Limitations of Synthetic Data
* **Simple:** Effects like the `2.98×` sign-up jump and `99%` survival were built into the data generator, so results prove method, not real-world truth.
* **Technical:** `data/razorpay_case_study.db` has flat 2025 seasonality, `₹0.15/tx` flat variable cost, and `0%` UPI fees.
* **Why Used:** Enables end-to-end SQL/Python/RCT demonstration without confidential Razorpay internals.
* **Alternatives:** Publicly aggregated industry datasets (lack merchant-level granularity).
* **Limitations:** Cannot be cited as empirical evidence of Razorpay's actual unit economics.
* **Follow-Up:** *"What's the point if the data is simulated?"* — It proves analytical judgment: catching right-censoring, fixing join bugs, normalizing DiD exposure, and enforcing A/B `STOP` rules.

### 20. What Would Change With Real Payment Gateway Data
* **Simple:** Card interchange (`~1.2%–1.8%`), GST, chargebacks, CAC, and multi-year LTV would all enter the rate-floor equation.
* **Technical:** Percentage-based interchange shifts variable cost from `₹0.15/tx` to `~1.3%` of GTV, pushing real card rate floors much higher than `0.057%–0.756%`.
* **Why Used:** Shows senior commercial awareness beyond the toy cost structure.
* **Alternatives:** Sensitivity table adding `1.2%` interchange in `PRODUCTION_READINESS.md`.
* **Limitations:** External interchange schedules are confidential to acquiring banks/gateways.
* **Follow-Up:** *"Would your `1.00%` promo still work with real interchange?"* — On blended domestic non-UPI + UPI, `1.00%` would likely sit near/below interchange on credit cards, requiring a higher floor (`~1.5%`) or a GMV cap (like Cashfree's `₹20L` cap).
