# Data Model Documentation — Razorpay Pricing Strategy Case Study

## 1. Physical vs. Derived Entities
This project does **not** use a hypothetical enterprise production database. Its physical core is a **2-table SQLite database** (`data/razorpay_case_study.db`), extended by **derived experiment tables** (`experiments/`) and **aggregated analytical CSVs** (`outputs/`):

| Layer | Entity / File | Grain | Primary Key | Foreign Keys |
| :--- | :--- | :--- | :--- | :--- |
| **Physical (SQLite)** | `merchants` | 1 row per merchant (`3,000`) | `merchant_id` | `referred_by_merchant_id` → `merchants.merchant_id` |
| **Physical (SQLite)** | `transactions` | 1 row per payment (`213,958`) | `transaction_id` | `merchant_id` → `merchants.merchant_id` |
| **Derived (the analysis)** | `merchant_assignment.csv` | 1 row per eligible merchant (`1,473`) | `merchant_id` | `merchant_id` → `merchants.merchant_id` |
| **Derived (the analysis)** | `experiment_metrics.csv` | 1 row per randomized merchant (`1,473`) | `merchant_id` | `merchant_id` → `merchant_assignment.merchant_id` |
| **Aggregated (the analysis/16)** | `scenario_matrix_results.csv` | 1 row per modeled scenario (`15`) | `Scenario` | None (model output) |
| **Aggregated (the analysis)** | `baseline_economics.csv` | 1 row per `payment_method` (`6`) | `payment_method` | Logical link to `transactions.payment_method` |

---

## 2. Documented Relationships
1. **`merchants` → `transactions` (`1 : 0..N`):** Each merchant processes zero or more payments. `LEFT JOIN` is required when measuring inactive/churned merchants.
2. **`merchants` → `merchants` (`1 : 0..N` Self-Join):** `referred_by_merchant_id` links a referred merchant back to the referring merchant; referral timing is derived via `julianday(m2.signup_date) - julianday(m1.signup_date)`.
3. **`merchants` → `merchant_assignment` (`1 : 0..1`):** Only the `1,473` eligible non-promo small-segment merchants (`freelancer`, `small_business`, `startup`) enter the the analysis experiment pool.
4. **`merchant_assignment` → `experiment_metrics` (`1 : 1`):** Every randomized merchant has one aggregated 2-month experiment outcome row (`C_i = R_i - VC_i - FC_i`).
