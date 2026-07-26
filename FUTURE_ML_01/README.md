# FUTURE_ML_01 — Sales & Demand Forecasting for Businesses

**Future Interns — Machine Learning Internship, Task 1**

## Overview
Builds a model to forecast future sales/demand from historical business data, evaluates it against a chronological holdout, and produces business-ready visual forecasts.

## Project Structure
```
FUTURE_ML_01/
├── data/
│   ├── generate_data.py     # synthetic 3-year daily sales dataset generator
│   └── sales_data.csv       # generated dataset (3 stores x 4 categories, 2022-2024)
├── notebooks/
│   └── sales_demand_forecasting.ipynb   # full analysis, executed with outputs
├── outputs/                 # exported charts (PNG)
└── README.md
```

## How to Run
```bash
pip install -r requirements.txt
python data/generate_data.py          # regenerate the dataset (optional, already included)
jupyter notebook notebooks/sales_demand_forecasting.ipynb
```

## Approach
1. **Data cleaning & aggregation** — combined store/category-level transactions into a daily revenue series.
2. **EDA** — trend, weekly seasonality, yearly (holiday) seasonality, category breakdown.
3. **Feature engineering** — calendar features + lag features (1/7/14-day) + rolling means (7/14/30-day), all leakage-safe (past values only).
4. **Modeling** — compared Linear Regression, Random Forest, and Gradient Boosting on a chronological 90-day holdout.
5. **Evaluation** — MAE, RMSE, MAPE, R².
6. **Forecasting** — recursive 30-day forward forecast using the best model.
7. **Business insights** — actionable recommendations on seasonality, staffing, and category strategy.

## Key Results
- Best model achieves ~7-9% MAPE on the 90-day holdout (tree-based ensembles outperform the linear baseline).
- Clear seasonal uplift identified around the Nov–Dec holiday period (~40-90% above baseline).

## Skills Demonstrated
Time-series analysis, feature engineering, regression modeling, model evaluation, forecasting, business interpretation & visualization.
