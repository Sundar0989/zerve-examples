import pandas as pd
import numpy as np

# Generate salary projections for the next 10 years (2023-2032)
future_years = np.arange(2023, 2033)
X_future = future_years.reshape(-1, 1)

# Make predictions
future_predictions = model.predict(X_future)

# Create projections dataframe
projections_df = pd.DataFrame({
    'year': future_years,
    'projected_salary_mean': future_predictions.round(2)
})

# Add confidence bounds (simple approach: using RMSE)
projections_df['lower_bound'] = (projections_df['projected_salary_mean'] - 2 * train_rmse).round(2)
projections_df['upper_bound'] = (projections_df['projected_salary_mean'] + 2 * train_rmse).round(2)

print(f"10-Year Salary Projections (2023-2032)")
print(f"\nProjected mean salaries:")
print(projections_df)
print(f"\nProjection summary:")
print(f"  2023: ${projections_df.iloc[0]['projected_salary_mean']:,.2f}")
print(f"  2032: ${projections_df.iloc[-1]['projected_salary_mean']:,.2f}")
print(f"  Total growth: ${projections_df.iloc[-1]['projected_salary_mean'] - projections_df.iloc[0]['projected_salary_mean']:,.2f}")