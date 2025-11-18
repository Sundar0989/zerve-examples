import pandas as pd

# Explore time periods covered in the dataset
time_summary = ds_salaries['work_year'].value_counts().sort_index()

print("Time Periods Covered:")
print("=" * 40)
for year, count in time_summary.items():
    print(f"  {year}: {count} records")
print(f"\nTotal years: {len(time_summary)}")
print(f"Date range: {ds_salaries['work_year'].min()} - {ds_salaries['work_year'].max()}")