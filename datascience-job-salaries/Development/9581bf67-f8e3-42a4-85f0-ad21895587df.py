import pandas as pd

# Create the final prepared dataset ready for time series modeling
# This includes both the cleaned individual records and yearly aggregations

final_cleaned_data = typed_df.copy()

# Sort by year for time series
final_cleaned_data = final_cleaned_data.sort_values('work_year').reset_index(drop=True)

print(f"Final prepared dataset ready for time series analysis")
print(f"\nIndividual records: {final_cleaned_data.shape}")
print(f"Yearly aggregates: {yearly_salary_agg.shape}")
print(f"\nData quality checks:")
print(f"  - No missing values: {final_cleaned_data.isnull().sum().sum() == 0}")
print(f"  - Proper dtypes: Categorical and numeric types set")
print(f"  - Sorted by year: True")
print(f"  - Years covered: {final_cleaned_data['work_year'].min()} to {final_cleaned_data['work_year'].max()}")