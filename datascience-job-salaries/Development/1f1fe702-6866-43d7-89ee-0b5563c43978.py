import pandas as pd

# Load the dataset from the file system
ds_salaries = pd.read_csv('ds_salaries.csv')

# Preview the dataset - display first few rows, shape, and basic info
print(f"Dataset shape: {ds_salaries.shape}")
print(f"\nFirst 10 rows:")
print(ds_salaries.head(10))
print(f"\nColumn names and types:")
print(ds_salaries.dtypes)
print(f"\nBasic statistics:")
print(ds_salaries.describe())

# Display the dataframe for preview
ds_salaries