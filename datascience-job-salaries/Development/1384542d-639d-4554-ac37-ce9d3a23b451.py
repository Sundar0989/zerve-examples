import numpy as np
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score

# Train a simple linear regression model for salary projection
# With only 3 data points, we use all data for training

# Prepare features and target
X_train = ts_data[['year_numeric']].values
y_train = ts_data['target'].values

# Train linear regression model
model = LinearRegression()
model.fit(X_train, y_train)

# Make predictions on training data (for validation metrics)
y_pred_train = model.predict(X_train)

# Calculate training metrics
train_mae = mean_absolute_error(y_train, y_pred_train)
train_rmse = np.sqrt(mean_squared_error(y_train, y_pred_train))
train_r2 = r2_score(y_train, y_pred_train)
train_mape = np.mean(np.abs((y_train - y_pred_train) / y_train)) * 100

print(f"Linear Regression Model Trained")
print(f"\nModel Coefficients:")
print(f"  Slope: ${model.coef_[0]:,.2f} per year")
print(f"  Intercept: ${model.intercept_:,.2f}")
print(f"\nTraining Performance:")
print(f"  MAE: ${train_mae:,.2f}")
print(f"  RMSE: ${train_rmse:,.2f}")
print(f"  R²: {train_r2:.4f}")
print(f"  MAPE: {train_mape:.2f}%")