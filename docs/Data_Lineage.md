# Data Lineage — Razorpay Pricing Strategy Case Study

```text
Simulated Source (data/razorpay_case_study.db, merchants.csv, transactions.csv)
   │
   ├──► [01_Data_Exploration_and_Schema.ipynb] ──► outputs/data_quality_summary.csv
   │
   ├──► [02_SQL_Hypothesis_Testing_H1_H5.ipynb]
   │        ├──► outputs/h1_acquisition_monthly.csv      ──► images/01_acquisition_seasonality.png
   │        ├──► outputs/h2_churned_timing_buckets.csv
   │        ├──► outputs/h3_profitability_split.csv
   │        ├──► outputs/h4_competitive_response.csv     ──► images/03_competitive_response_and_referrals.png
   │        └──► outputs/h5_referral_rates.csv
   │
   ├──► [03_Survival_Analysis_Retention.ipynb]
   │        └──► outputs/km_survival_horizons.csv        ──► images/04_kaplan_meier_survival.png
   │
   ├──► [04_Price_Elasticity_and_Rate_Floor.ipynb]
   │        ├──► outputs/price_elasticity_did.csv         ──► images/05_price_elasticity_did.png
   │        └──► outputs/segment_rate_floors.csv         ──► images/02_profitability_and_rate_floor.png
   │
   ├──► [05_Scenario_Modeling_and_Sensitivity.ipynb]
   │        ├──► outputs/scenario_baseline.csv
   │        ├──► outputs/scenario_matrix_results.csv     ──► images/06_scenario_comparison.png
   │        ├──► outputs/scenario_rate_floor_breakeven.csv ─► images/07_rate_floor_and_breakeven.png
   │        └──► outputs/scenario_heatmap_grid.csv       ──► images/08_duration_competitor_heatmap.png
   │
   ├──► [06_AB_Test_Design_and_Validation.ipynb + src/*.py]
   │        ├──► experiments/merchant_assignment.csv
   │        ├──► experiments/experiment_metrics.csv
   │        ├──► experiments/ab_test_results.csv
   │        ├──► outputs/ab_test_summary.csv             ──► images/09_ab_test_power_curve.png
   │        └──► outputs/ab_test_guardrails.csv          ──► images/10_ab_test_results_and_ci.png
   │
   └──► [Power BI Desktop (the analysis) / the analysis Executive Report / the analysis Presentation]
```
