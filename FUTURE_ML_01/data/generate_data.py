"""
Generates a realistic synthetic daily sales dataset for a retail business.
Includes trend, weekly seasonality, yearly seasonality, holiday spikes,
promotions, and random noise -- across 3 store locations and 4 product
categories, so the dataset resembles real business sales data.
"""
import numpy as np
import pandas as pd

np.random.seed(42)

start_date = "2022-01-01"
end_date = "2024-12-31"
dates = pd.date_range(start_date, end_date, freq="D")

categories = ["Electronics", "Grocery", "Apparel", "Home & Living"]
stores = ["Store_A", "Store_B", "Store_C"]

# base demand level per category
base_demand = {"Electronics": 120, "Grocery": 300, "Apparel": 90, "Home & Living": 70}
trend_rate = {"Electronics": 0.04, "Grocery": 0.02, "Apparel": 0.015, "Home & Living": 0.01}
store_multiplier = {"Store_A": 1.2, "Store_B": 1.0, "Store_C": 0.75}

# a few fixed "holiday" boost dates each year (month, day)
holidays = [(1, 1), (3, 8), (8, 15), (10, 2), (11, 25), (12, 25), (12, 31)]

rows = []
for store in stores:
    for cat in categories:
        for i, d in enumerate(dates):
            t = i / 365.0
            trend = base_demand[cat] * (1 + trend_rate[cat] * t)

            # weekly seasonality: weekends higher for Apparel/Electronics, Grocery peaks Fri/Sat
            dow = d.dayofweek  # 0=Mon
            if cat in ["Electronics", "Apparel"]:
                weekly = 1.25 if dow in [5, 6] else 1.0
            else:
                weekly = 1.3 if dow in [4, 5] else 0.95

            # yearly seasonality (sinusoidal, peak around Nov-Dec for shopping season)
            yearly = 1 + 0.25 * np.sin(2 * np.pi * (d.dayofyear - 250) / 365)

            # holiday spike
            holiday_boost = 1.0
            if (d.month, d.day) in holidays:
                holiday_boost = 1.9
            elif (d.month == 11 and d.day >= 20) or (d.month == 12 and d.day <= 26):
                holiday_boost = 1.4  # holiday shopping season

            # random promotions ~5% of days, boosts sales by 30-70%
            promo = 1.0
            is_promo = np.random.rand() < 0.05
            if is_promo:
                promo = 1 + np.random.uniform(0.3, 0.7)

            noise = np.random.normal(0, 0.08)

            demand = (
                trend
                * weekly
                * yearly
                * holiday_boost
                * promo
                * store_multiplier[store]
                * (1 + noise)
            )
            demand = max(0, demand)
            units_sold = int(np.random.poisson(demand))

            price = {"Electronics": 150, "Grocery": 8, "Apparel": 35, "Home & Living": 45}[cat]
            price = price * np.random.uniform(0.95, 1.05)
            revenue = round(units_sold * price, 2)

            rows.append({
                "date": d.strftime("%Y-%m-%d"),
                "store": store,
                "category": cat,
                "units_sold": units_sold,
                "revenue": revenue,
                "is_promo": int(is_promo),
            })

df = pd.DataFrame(rows)
df.to_csv("/home/claude/FUTURE_ML_01/data/sales_data.csv", index=False)
print("Saved dataset with shape:", df.shape)
print(df.head())
