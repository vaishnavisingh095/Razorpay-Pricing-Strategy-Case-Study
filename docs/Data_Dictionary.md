# Data Dictionary — Razorpay Pricing Strategy Case Study

> **Note:** All data in `data/razorpay_case_study.db`, `data/merchants.csv`, and `data/transactions.csv` is **100% simulated** (`3,000` merchants, `213,958` transactions, `2025-01-01` to `2026-06-30`).

---

## 1. `merchants` Table (`3,000` rows — one row per merchant)

| Column | Type | Nulls | Business Purpose |
| :--- | :--- | :--- | :--- |
| `merchant_id` | `TEXT` | 0 | Primary key linking to `transactions.merchant_id` |
| `segment` | `TEXT` | 0 | Merchant tier (`freelancer`, `small_business`, `startup`, `mid_market`, `enterprise`) |
| `signup_date` | `TEXT` | 0 | Cohort timing (`2025-01-01` to `2026-03-31`), retention, and 6-month referral check |
| `is_promo_signup` | `INTEGER` | 0 | `1` if joined during Q1 2026 0% promo (only small segments), else `0` |
| `considered_competitor` | `TEXT` | 936 | Onboarding survey answer (`Cashfree`, `PayU`, `No Response`, or `NULL`) for H4 |
| `referred_by_merchant_id` | `TEXT` | 2,632 | Self-join foreign key to `merchants.merchant_id` for H5 |
| `fixed_cost_share_monthly` | `REAL` | 0 | Allocated monthly fixed cost (infrastructure, fraud, compliance) for H3 & rate floor |

---

## 2. `transactions` Table (`213,958` rows — one row per payment)

| Column | Type | Nulls | Business Purpose |
| :--- | :--- | :--- | :--- |
| `transaction_id` | `TEXT` | 0 | Primary key |
| `merchant_id` | `TEXT` | 0 | Foreign key to `merchants.merchant_id` |
| `transaction_date` | `TEXT` | 0 | Payment date (`2025-01-02` to `2026-06-30`) used for recency, churn, and Q1/Q2 DiD |
| `transaction_amount` | `REAL` | 0 | Gross Transaction Value (GTV) in INR |
| `fee_rate_applied` | `REAL` | 0 | Fee rate charged (`0.00` for UPI or promo-window tx; `~0.015–0.021` otherwise) |
| `variable_cost_per_transaction` | `REAL` | 0 | Per-transaction processing cost (~₹0.15) for KPI tree & H3 |
| `payment_method` | `TEXT` | 0 | `UPI`, `Card`, `Netbanking`, `Wallet`, `EMI`, `International Card` |
