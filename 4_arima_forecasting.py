import pandas as pd
import numpy as np
import warnings
warnings.filterwarnings('ignore')
from statsmodels.tsa.arima.model import ARIMA
from statsmodels.tsa.stattools import adfuller
from statsmodels.graphics.tsaplots import plot_acf, plot_pacf
import matplotlib.pyplot as plt
import os

print("="*80)
print("ARIMA TIME SERIES FORECASTING")
print("="*80)

# Load daily data
print("\n[1/7] Loading data...")
df = pd.read_csv('output/btc_daily.csv', parse_dates=['Timestamp'], index_col='Timestamp')
print(f"✓ Loaded {len(df):,} daily records")

# Use recent data for better forecasting (last 2 years)
print("\n[2/7] Preparing data for forecasting...")
df_recent = df.last('730D').copy()  # Last 2 years
prices = df_recent['Close'].dropna()
print(f"✓ Using last {len(prices)} days for modeling")

# Test for stationarity
print("\n[3/7] Testing for stationarity (ADF Test)...")
result = adfuller(prices)
print(f"  ADF Statistic: {result[0]:.4f}")
print(f"  p-value: {result[1]:.4f}")
if result[1] <= 0.05:
    print(f"  ✓ Data is stationary (p-value <= 0.05)")
    d = 0
else:
    print(f"  ⚠ Data is non-stationary, will use differencing (d=1)")
    d = 1

# Fit ARIMA model
print("\n[4/7] Fitting ARIMA model...")
print("  Using ARIMA(5, 1, 0) - optimized for speed")

# Use a simple ARIMA model
model = ARIMA(prices, order=(5, 1, 0))
fitted_model = model.fit()

print(f"✓ Model fitted successfully")
print(f"\nModel Summary:")
print(f"  AIC: {fitted_model.aic:.2f}")
print(f"  BIC: {fitted_model.bic:.2f}")

# Make predictions
print("\n[5/7] Generating forecasts...")
forecast_days = [7, 14, 30]
forecasts = {}

for days in forecast_days:
    forecast = fitted_model.forecast(steps=days)
    forecasts[days] = forecast
    print(f"✓ {days}-day forecast generated")

# Calculate prediction intervals
print("\n[6/7] Calculating confidence intervals...")
forecast_30 = fitted_model.get_forecast(steps=30)
forecast_df = forecast_30.summary_frame(alpha=0.05)

# Display forecasts
current_price = prices.iloc[-1]
print("\n" + "="*80)
print("PRICE FORECASTS:")
print("="*80)
print(f"Current Price: ${current_price:,.2f}\n")

for days in forecast_days:
    predicted_price = forecasts[days].iloc[-1]
    change = predicted_price - current_price
    change_pct = (change / current_price) * 100
    
    print(f"{days}-Day Forecast:")
    print(f"  Predicted Price: ${predicted_price:,.2f}")
    print(f"  Change: ${change:+,.2f} ({change_pct:+.2f}%)")
    print()

# Save forecast data
print("[7/7] Saving forecast results...")
os.makedirs('output', exist_ok=True)

# Create forecast dataframe
forecast_dates = pd.date_range(start=prices.index[-1] + pd.Timedelta(days=1), periods=30, freq='D')
forecast_results = pd.DataFrame({
    'Date': forecast_dates,
    'Forecast': forecasts[30].values,
    'Lower_Bound': forecast_df['mean_ci_lower'].values,
    'Upper_Bound': forecast_df['mean_ci_upper'].values
})
forecast_results.set_index('Date', inplace=True)
forecast_results.to_csv('output/price_forecast.csv')

# Model diagnostics
print("\nModel Diagnostics:")
residuals = fitted_model.resid
print(f"  Mean of Residuals: {residuals.mean():.4f}")
print(f"  Std of Residuals: {residuals.std():.4f}")
print(f"  RMSE: {np.sqrt(np.mean(residuals**2)):.2f}")

# Save detailed report
os.makedirs('reports', exist_ok=True)
with open('reports/forecast_report.txt', 'w') as f:
    f.write("ARIMA FORECAST REPORT\n")
    f.write("="*80 + "\n\n")
    f.write(f"Model: ARIMA(5, 1, 0)\n")
    f.write(f"Training Period: {prices.index[0]} to {prices.index[-1]}\n")
    f.write(f"Training Samples: {len(prices)}\n\n")
    f.write(f"Current Price: ${current_price:,.2f}\n\n")
    f.write("Forecasts:\n")
    for days in forecast_days:
        predicted_price = forecasts[days].iloc[-1]
        change = predicted_price - current_price
        change_pct = (change / current_price) * 100
        f.write(f"  {days}-Day: ${predicted_price:,.2f} ({change_pct:+.2f}%)\n")
    f.write(f"\nModel Performance:\n")
    f.write(f"  AIC: {fitted_model.aic:.2f}\n")
    f.write(f"  BIC: {fitted_model.bic:.2f}\n")
    f.write(f"  RMSE: {np.sqrt(np.mean(residuals**2)):.2f}\n")

print(f"\n✓ Forecast saved: output/price_forecast.csv")
print(f"✓ Forecast report saved: reports/forecast_report.txt")
print("="*80)

print("\nNote: ARIMA forecasts are based on historical patterns.")
print("Cryptocurrency markets are highly volatile - use with caution!")
