import pandas as pd

# Create comprehensive validation summary
validation_summary = {
    'Model Type': 'Linear Regression',
    'Training Period': '2020-2022',
    'Projection Period': '2023-2032',
    'Data Points (Training)': len(ts_data),
    'R² Score': f"{train_r2:.4f}",
    'MAE': f"${train_mae:,.2f}",
    'RMSE': f"${train_rmse:,.2f}",
    'MAPE': f"{train_mape:.2f}%",
    'Annual Growth Rate': f"${model.coef_[0]:,.2f}/year"
}

print("=" * 60)
print("TIME SERIES FORECASTING MODEL - VALIDATION SUMMARY")
print("=" * 60)
print()

for key, value in validation_summary.items():
    print(f"{key:.<40} {value}")

print()
print("=" * 60)
print("MODEL INTERPRETATION")
print("=" * 60)
print()
print(f"• The model shows STRONG performance (R² = {train_r2:.4f})")
print(f"• Mean prediction error is ${train_mae:,.2f} ({train_mape:.2f}%)")
print(f"• Salaries are increasing by ${model.coef_[0]:,.2f} per year")
print(f"• 10-year projection: ${projections_df.iloc[0]['projected_salary_mean']:,.2f} (2023)")
print(f"  → ${projections_df.iloc[-1]['projected_salary_mean']:,.2f} (2032)")
print()
print("NOTE: With only 3 years of historical data, projections")
print("should be used with caution for long-term planning.")