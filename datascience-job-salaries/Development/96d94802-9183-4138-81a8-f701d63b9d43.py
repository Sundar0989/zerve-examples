import pandas as pd

# Convert categorical columns to category dtype for efficiency
categorical_columns = ['experience_level', 'employment_type', 'job_title', 
                       'salary_currency', 'employee_residence', 
                       'company_location', 'company_size']

typed_df = cleaned_df.copy()
for _col in categorical_columns:
    typed_df[_col] = typed_df[_col].astype('category')

# Verify work_year is int (already is based on exploration)
# Verify numeric columns are correct types
print(f"Data type conversion complete")
print(f"\nUpdated dtypes:")
print(typed_df.dtypes)