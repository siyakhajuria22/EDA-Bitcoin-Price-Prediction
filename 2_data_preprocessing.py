import pandas as pd
import numpy as np
import os

print("="*80)
print("BITCOIN DATA PREPROCESSING")
print("="*80)

# Load data
print("\n[1/5] Loading data...")
df = pd.read_csv('data/btcusd_1-min_data.csv')
df['Timestamp'] = pd.to_datetime(df['Timestamp'], unit='s')
df.set_index('Timestamp', inplace=True)
print(f"✓ Loaded {len(df):,} records")

# Handle missing values
print("\n[2/5] Handling missing values...")
original_count = len(df)
df = df.dropna()
print(f"✓ Removed {original_count - len(df):,} rows with missing values")

# Remove duplicates
print("\n[3/5] Removing duplicates...")
original_count = len(df)
df = df[~df.index.duplicated(keep='first')]
print(f"✓ Removed {original_count - len(df):,} duplicate records")

# Remove outliers using IQR method
print("\n[4/5] Detecting outliers...")
Q1 = df['Close'].quantile(0.25)
Q3 = df['Close'].quantile(0.75)
IQR = Q3 - Q1
lower_bound = Q1 - 3 * IQR
upper_bound = Q3 + 3 * IQR

outliers = ((df['Close'] < lower_bound) | (df['Close'] > upper_bound)).sum()
print(f"  Found {outliers:,} outliers (keeping them for crypto volatility)")

# Create aggregated datasets
print("\n[5/5] Creating aggregated datasets...")

# Daily data
print("  - Creating daily dataset...")
df_daily = df.resample('D').agg({
    'Open': 'first',
    'High': 'max',
    'Low': 'min',
    'Close': 'last',
    'Volume': 'sum'
}).dropna()

# Hourly data
print("  - Creating hourly dataset...")
df_hourly = df.resample('H').agg({
    'Open': 'first',
    'High': 'max',
    'Low': 'min',
    'Close': 'last',
    'Volume': 'sum'
}).dropna()

# Feature engineering
print("  - Adding derived features...")

# Daily returns
df_daily['Returns'] = df_daily['Close'].pct_change() * 100
df_daily['Log_Returns'] = np.log(df_daily['Close'] / df_daily['Close'].shift(1))

# Price changes
df_daily['Price_Change'] = df_daily['Close'] - df_daily['Open']
df_daily['Price_Change_Pct'] = (df_daily['Price_Change'] / df_daily['Open']) * 100

# High-Low spread
df_daily['HL_Spread'] = df_daily['High'] - df_daily['Low']
df_daily['HL_Spread_Pct'] = (df_daily['HL_Spread'] / df_daily['Close']) * 100

# Moving averages
df_daily['MA_7'] = df_daily['Close'].rolling(window=7).mean()
df_daily['MA_30'] = df_daily['Close'].rolling(window=30).mean()
df_daily['MA_90'] = df_daily['Close'].rolling(window=90).mean()

# Volatility (30-day rolling standard deviation)
df_daily['Volatility_30d'] = df_daily['Returns'].rolling(window=30).std()

# Save processed data
os.makedirs('output', exist_ok=True)
df_daily.to_csv('output/btc_daily.csv')
df_hourly.to_csv('output/btc_hourly.csv')

print("\n" + "="*80)
print("PREPROCESSING SUMMARY:")
print("="*80)
print(f"Original Data: {len(df):,} records")
print(f"Daily Data: {len(df_daily):,} records")
print(f"Hourly Data: {len(df_hourly):,} records")
print(f"\nFeatures Added:")
print(f"  - Returns (daily % change)")
print(f"  - Log Returns")
print(f"  - Price Change ($)")
print(f"  - Price Change (%)")
print(f"  - High-Low Spread")
print(f"  - Moving Averages (7, 30, 90 days)")
print(f"  - 30-day Rolling Volatility")

print(f"\n✓ Processed data saved:")
print(f"  - output/btc_daily.csv")
print(f"  - output/btc_hourly.csv")
print("="*80)
