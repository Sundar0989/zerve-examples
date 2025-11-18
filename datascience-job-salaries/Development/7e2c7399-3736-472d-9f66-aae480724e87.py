import pandas as pd

# Aggregate salary data by year for time series analysis
yearly_salary_agg = typed_df.groupby('work_year').agg({
    'salary_in_usd': ['mean', 'median', 'std', 'min', 'max', 'count'],
    'remote_ratio': 'mean'
}).round(2)

# Flatten column names
yearly_salary_agg.columns = ['_'.join(col).strip() for col in yearly_salary_agg.columns.values]

# Reset index so work_year becomes a column for easier time series modeling
yearly_salary_agg = yearly_salary_agg.reset_index()

print(f"Yearly aggregation complete")
print(f"Shape: {yearly_salary_agg.shape}")
print(f"\nYearly summary:")
print(yearly_salary_agg)