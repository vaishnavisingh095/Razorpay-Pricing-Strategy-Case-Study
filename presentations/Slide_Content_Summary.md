# Leadership Presentation — Slide Content Summary (14 Slides)

1. **Title Slide:** Razorpay Payment Gateway Pricing Strategy — *Should Razorpay Match Cashfree's 0% Promo—and What Rate Floor Protects Unit Economics?*
2. **Executive Decision:** Run a 2-month `1.00%` non-UPI promo for new small-segment merchants (`0.76% / 0.16% / 0.06%` floors; `+₹3.03L` expected incremental contribution).
3. **Business Problem:** Cashfree's 0% offer threatens Razorpay's future enterprise pipeline despite low short-term small-merchant margins.
4. **Data & Methodology:** 3,000 simulated merchants, 213,958 tx; SQL (H1–H5) + Kaplan-Meier + DiD elasticity + 4D scenario matrix + stratified CUPED RCT.
5. **Baseline Economics:** Frozen Q1 2026 (`₹68.12 Cr` GTV, `₹52.31 L` rev, `₹52.28 L` contribution, `0.7675%` margin; UPI `61.77%` tx earning `₹0`).
6. **Competitive Positioning:** Cashfree (`1.95%` / `0%` promo) and PayU (`2.0%`) are real rivals; mixed reviews mean reliability alone won't block defection.
7. **Promotional Scenarios (`06_scenario_comparison.png`):** `1.00%` maximizes in-promo incremental contribution (`+₹5.32 L`), whereas `0.00%` loses `-₹1,212`.
8. **Duration & Competitor Matching (`08_duration_competitor_heatmap.png`):** `1.00%` stays contribution-positive (`+₹1.06 L` over 2m) even at `100%` matching.
9. **UPI Flat Platform Fee:** `₹2` flat fee on `60%` eligible UPI tx adds `+₹19.7k` net UPI contribution across small segments.
10. **Rate Floor & Break-Even (`07_rate_floor_and_breakeven.png`):** Segment floors (`0.7560%` / `0.1584%` / `0.0569%`); discounting existing base requires `+100.1%` volume.
11. **A/B Test Validation (`10_ab_test_results_and_ci.png`):** Simulated RCT on existing merchants triggers `STOP` (`-₹651.90` CUPED despite `+48.67%` volume).
12. **Dashboard & Monitoring:** 5-page Power BI architecture refreshed directly from `outputs/`.
13. **Risks & Implementation:** Controlled 2-month launch with explicit Success (`>= +₹3.03 L`), Warning, and Failure (`< ₹0`) gates.
14. **Final Recommendation:** Approve `1.00%` new-merchant promo for 2 months with segment floors.
