# Production Readiness Assessment

This document separates what is **already implemented** in this portfolio case study from what would be required to deploy the pricing strategy in a **live payment gateway production environment**.

| Area | Implemented in Case Study (Simulated) | Required for Production Deployment |
| :--- | :--- | :--- |
| **Merchant & Tx Data** | Synthetic SQLite (`3,000` merchants, `213,958` tx) | Live warehouse tables (Snowflake/BigQuery) with real-time CDC ingestion |
| **Payment Method Pricing** | Uniform `~2.0%` non-UPI, `0%` UPI (`fee_rate_applied`) | Granular card-network/BIN pricing (RuPay, Visa, Mastercard, Amex, EMI, Int'l) |
| **Interchange & Network Costs** | Flat `₹0.15/tx` simulated variable cost | True percentage-based interchange + scheme fees + acquiring bank MDR |
| **GST & Taxes** | Mentioned in external research (`18%` GST on fee) | Automated GST invoicing, TDS/TCS reconciliation, and net-of-tax margin accounting |
| **Refunds & Chargebacks** | Simulated `1.2%` guardrail rate in Phase 15 | Actual dispute/chargeback loss rates, non-refundable gateway fee policies |
| **Settlement & Reconciliation** | Not modeled (assumes instant recognition) | T+1 / instant settlement float costs, nodal account reconciliation |
| **Merchant Acquisition Cost (CAC)** | Excluded (focuses on contribution post-signup) | Paid marketing, sales-assist, and KYC onboarding cost per merchant |
| **Merchant LTV & Churn** | 180-day Kaplan-Meier survival + 3m post-promo proxy | Multi-year cohort LTV curves incorporating segment graduation (SMB → Enterprise) |
| **Fraud & Risk Costs** | Bundled into `fixed_cost_share_monthly` | Per-transaction fraud loss, KYC verification cost, and risk reserve holds |
| **Pricing & Compliance** | RBI zero-MDR UPI context + ₹2 flat-fee scenario | Legal/RBI/NPCI compliance review of platform/convenience fee structures |
| **Experiment Assignment** | Python `src/randomization.py` (50/50 stratified) | Production feature-flagging / billing-engine pricing rule assignment |
| **Data Privacy & Access Control** | Synthetic IDs (`merchant_id`), zero PII | RBAC, PCI-DSS compliance, PII tokenization, and audit logging |
