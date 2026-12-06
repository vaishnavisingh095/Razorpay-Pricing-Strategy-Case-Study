# Cross-Deliverable Reconciliation Matrix

Every material financial and statistical figure was independently verified against `data/razorpay_case_study.db` and `outputs/*.csv` on December 6, 2026.

| Metric | Source of Truth | Python | CSV | Report (MD/PDF) | Presentation (PPTX) | Status |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: |
| **Baseline Volume (3m Q1 2026)** | `data/razorpay_case_study.db` | `₹68,12,06,336.34` | `₹68,12,06,336.34` | `₹68,12,06,336.34` | `₹68.12 Cr` | **PASS** |
| **Baseline Revenue (3m Q1 2026)** | `data/razorpay_case_study.db` | `₹52,30,951.73` | `₹52,30,951.73` | `₹52,30,951.73` | `₹52,30,951.73` | **PASS** |
| **Baseline Variable Cost (3m)** | `data/razorpay_case_study.db` | `₹2,976.59` | `₹2,976.59` | `₹2,976.59` | `₹2,976.59` | **PASS** |
| **Baseline Contribution (3m)** | `data/razorpay_case_study.db` | `₹52,27,975.14` | `₹52,27,975.14` (`baseline_economics` sum: `.15` rounding) | `₹52,27,975.14` | `₹52,27,975.14` | **PASS** |
| **Baseline Margin** | `Contribution / Volume` | `0.7675%` | `0.7675%` | `0.7675%` | `0.7675%` | **PASS** |
| **UPI Baseline Contrib** | `data/razorpay_case_study.db` | `-₹1,839.03` | `-₹1,839.03` | `-₹1,839.03` | `-₹1,839.03` | **PASS** |
| **Q1 Enrolled Fixed Cost (3 Seg)** | `data/razorpay_case_study.db` | `₹4,38,335.22` | `₹4,38,335.22` | `₹4,38,335.22` | `₹4,38,335.22` | **PASS** |
| **Segment Floors (No UPI Fee)** | `04` & `05` notebooks | `0.7560% / 0.1584% / 0.0569%` | `0.7560% / 0.1584% / 0.0569%` | `0.7560% / 0.1584% / 0.0569%` | `0.7560% / 0.1584% / 0.0569%` | **PASS** |
| **REC Inc. Contribution (2m)** | `05` notebook | `+₹3,03,485.88` | `+₹3,03,485.88` | `+₹3,03,485.88` | `+₹3.03 Lakh` | **PASS** |
| **Downside Inc. Contrib (2m)** | `05` notebook | `+₹1,06,407.08` | `+₹1,06,407.08` | `+₹1,06,407.08` | `+₹1.06 Lakh` | **PASS** |
| **KM 180d Survival & Log-Rank p** | `03` notebook | `99.00% vs 88.26%`, `p=6.97e-17` | `99.00% vs 88.26%`, `p=6.97e-17` | `99.00% vs 88.26%`, `p=6.97e-17` | `99.00% vs 88.26%` | **PASS** |
| **Observational DiD (Q1→Q2)** | `04` notebook | `-9.6%` (`p=0.2417` paired) | `-27.2%` vs `-17.6%` | `-9.6%` observational | `-9.6%` observational | **PASS** |
| **Simulated A/B CUPED Effect** | `06` notebook (`src/`) | `-₹651.90` (`STOP`) | `-₹651.9036` (`STOP`) | `-₹651.90` (`STOP`) | `-₹651.90` (`STOP`) | **PASS** |
