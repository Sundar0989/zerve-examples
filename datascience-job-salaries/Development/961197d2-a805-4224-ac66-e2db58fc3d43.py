import pandas as pd

# Explore dataset features
print("Dataset Features Summary:")
print("=" * 50)
print(f"\nTotal Records: {len(ds_salaries)}")
print(f"Total Features: {len(ds_salaries.columns)}")

print("\n\nFeature Details:")
print("-" * 50)
for col in ds_salaries.columns:
    dtype = ds_salaries[col].dtype
    unique_count = ds_salaries[col].nunique()
    null_count = ds_salaries[col].isnull().sum()
    
    print(f"\n{col}:")
    print(f"  Type: {dtype}")
    print(f"  Unique values: {unique_count}")
    print(f"  Null values: {null_count}")