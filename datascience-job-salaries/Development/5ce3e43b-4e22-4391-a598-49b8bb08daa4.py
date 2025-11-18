import pandas as pd
import numpy as np

# Prepare time series data for modeling
# We have only 3 years of data (2020-2022), so we'll use linear regression with trends

# Create a clean time series dataset from yearly aggregates
ts_data = yearly_salary_agg.copy()

# Create year feature (as numeric for modeling)
ts_data['year_numeric'] = ts_data['work_year']

# Target variable: mean salary in USD
ts_data['target'] = ts_data['salary_in_usd_mean']

print(f"Time series data prepared")
print(f"Shape: {ts_data.shape}")
print(f"\nData preview:")
print(ts_data[['work_year', 'year_numeric', 'target']])
print(f"\nYears: {ts_data['work_year'].min()} to {ts_data['work_year'].max()}")