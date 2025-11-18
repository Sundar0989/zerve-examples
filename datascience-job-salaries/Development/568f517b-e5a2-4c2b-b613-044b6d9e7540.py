import pandas as pd

# Check for missing values in the cleaned dataset
null_summary = cleaned_df.isnull().sum()
total_nulls = null_summary.sum()

print(f"Missing Values Summary:")
print(f"Total missing values: {total_nulls}")
print(f"\nPer column:")
print(null_summary)