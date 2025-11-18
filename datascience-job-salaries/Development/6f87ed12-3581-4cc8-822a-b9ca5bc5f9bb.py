import matplotlib.pyplot as plt
import pandas as pd

# Visualize historical data and projections
fig, ax = plt.subplots(figsize=(12, 6))

# Plot historical data
ax.plot(ts_data['work_year'], ts_data['target'], 
        marker='o', markersize=10, linewidth=2, 
        color='#2E86AB', label='Historical Data (2020-2022)')

# Plot projections
ax.plot(projections_df['year'], projections_df['projected_salary_mean'], 
        marker='s', markersize=8, linewidth=2, linestyle='--',
        color='#A23B72', label='Projected (2023-2032)')

# Plot confidence interval
ax.fill_between(projections_df['year'], 
                projections_df['lower_bound'], 
                projections_df['upper_bound'],
                alpha=0.2, color='#A23B72', label='95% Confidence Interval')

# Formatting
ax.set_xlabel('Year', fontsize=12, fontweight='bold')
ax.set_ylabel('Mean Salary (USD)', fontsize=12, fontweight='bold')
ax.set_title('Data Science Salary Forecast: 10-Year Projection', 
             fontsize=14, fontweight='bold', pad=20)
ax.legend(fontsize=10, loc='upper left')
ax.grid(True, alpha=0.3, linestyle='--')

# Format y-axis as currency
ax.yaxis.set_major_formatter(plt.FuncFormatter(lambda x, p: f'${x:,.0f}'))

plt.tight_layout()
plt.show()

print("Salary forecast visualization created")