import pandas as pd

# Display key statistics for numeric columns
print("Numeric Features Statistics:")
print("=" * 60)

numeric_cols = ['salary', 'salary_in_usd', 'remote_ratio']

for col_name in numeric_cols:
    print(f"\n{col_name}:")
    print(f"  Min: {ds_salaries[col_name].min():,.0f}")
    print(f"  Max: {ds_salaries[col_name].max():,.0f}")
    print(f"  Mean: {ds_salaries[col_name].mean():,.2f}")
    print(f"  Median: {ds_salaries[col_name].median():,.0f}")
    print(f"  Std Dev: {ds_salaries[col_name].std():,.2f}")

print("\n\nCategorical Features Distribution:")
print("=" * 60)

categorical_cols = ['experience_level', 'employment_type', 'company_size']

for col_name in categorical_cols:
    print(f"\n{col_name}:")
    value_counts = ds_salaries[col_name].value_counts()
    for val, cnt in value_counts.items():
        pct = (cnt / len(ds_salaries)) * 100
        print(f"  {val}: {cnt} ({pct:.1f}%)")