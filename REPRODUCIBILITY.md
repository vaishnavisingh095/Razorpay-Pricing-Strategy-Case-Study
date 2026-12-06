# Reproducibility Guide

## 1. Environment Requirements
* **Python Version:** Python `3.11+` (verified on Python `3.14.3` on macOS).
* **Dependencies (`requirements.txt`):** `pandas>=2.0.0`, `numpy>=1.24.0`, `matplotlib>=3.7.0`, `seaborn>=0.12.0`, `scipy>=1.10.0`, `jupyter>=1.0.0`, `nbformat>=5.9.0`, `nbconvert>=7.0.0` (plus `python-pptx` and `reportlab` if regenerating `.pptx`/`.pdf`).

## 2. Virtual Environment & Setup

```bash
git clone https://github.com/vaishnavisingh095/Razorpay-Pricing-Strategy-Case-Study.git
cd Razorpay-Pricing-Strategy-Case-Study
python3 -m venv myenv
source myenv/bin/activate
pip install -r requirements.txt
```

## 3. Dataset Requirements
* `data/razorpay_case_study.db` (SQLite, `3,000` merchants, `213,958` transactions)
* `data/merchants.csv` & `data/transactions.csv` (CSV mirrors)
* All paths inside `notebooks/` use relative paths (`../data/...`, `../outputs/...`, `../images/...`) so no absolute paths exist in the notebooks.

## 4. Execution Order (Notebooks & Scripts)
Run notebooks sequentially from inside `notebooks/` so all CSVs in `outputs/`, charts in `images/`, and experiment artifacts in `experiments/` regenerate deterministically:

```bash
cd notebooks
jupyter nbconvert --to notebook --execute --inplace 01_Data_Exploration_and_Schema.ipynb
jupyter nbconvert --to notebook --execute --inplace 02_SQL_Hypothesis_Testing_H1_H5.ipynb
jupyter nbconvert --to notebook --execute --inplace 03_Survival_Analysis_Retention.ipynb
jupyter nbconvert --to notebook --execute --inplace 04_Price_Elasticity_and_Rate_Floor.ipynb
jupyter nbconvert --to notebook --execute --inplace 05_Scenario_Modeling_and_Sensitivity.ipynb
jupyter nbconvert --to notebook --execute --inplace 06_AB_Test_Design_and_Validation.ipynb
```

## 5. Random Seeds & Determinism
* **Stratified Randomization (`src/randomization.py`):** `seed=42` (`np.random.default_rng(42)`).
* **Simulated Experiment Outcomes (`src/experiment_metrics.py`):** `seed=123` (`np.random.default_rng(123)`).

## 6. Known Limitations & Troubleshooting
* **Power BI (`.pbix`):** Requires Power BI Desktop on Windows (`Get Data → Folder → outputs/`).
* **Pandas 3.0+ Compatibility:** `src/randomization.py` iterates over `groupby(...).groups` rather than `groupby(...).apply(...)` to avoid grouping-column drops in pandas 3.0+.
