import pandas as pd
import numpy as np

# Day 1 (reference)
df_day1 = pd.DataFrame({
    "id": range(1, 101),
    "amount": np.random.randint(10, 100, 100),
    "country": np.random.choice(["IN", "US", "UK"], 100),
})

df_day1.to_parquet("data/day1.parquet")

# Day 2 (current with drift)
df_day2 = pd.DataFrame({
    "id": range(1, 101),
    "amount": np.random.randint(10, 100, 100),
    "country": np.random.choice(["IN", "US", "UK"], 100),
    "currency": "USD",  # NEW COLUMN → schema drift
})

df_day2.loc[:30, "amount"] = None  # NULL DRIFT

df_day2.to_parquet("data/day2.parquet")

print("Sample parquet files created")