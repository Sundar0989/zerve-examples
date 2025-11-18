import pandas as pd

# Drop the unnecessary index column 'Unnamed: 0'
cleaned_df = ds_salaries.drop(columns=['Unnamed: 0'])

print(f"Removed 'Unnamed: 0' column")
print(f"Dataset shape: {cleaned_df.shape}")