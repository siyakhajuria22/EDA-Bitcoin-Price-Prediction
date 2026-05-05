import pandas as pd
import numpy as np
from datetime import datetime
import os

print("="*80)
print("BITCOIN DATA EXPLORATION")
print("="*80)

# Load data
print("\n[1/6] Loading data...")
df = pd.read_csv('data/btcusd_1-min_data.csv')

# Convert timestamp to datetime
df['Timestamp'] = pd.to_datetime(df['Timestamp'], unit='s')
df.set_index('Timestamp', inplace=True)

print(f"✓ Data loaded successfully!")
print(f"  Total records: {len(df):,}")
print(f"  Memory usage: {df.memory_usage(deep=True).sum() / 1024**2:.2f} MB")

# Basic information
print("\n[2/6] Dataset Information:")
print(f"  Time range: {df.index.min()} to {df.index.max()}")
print(f"  Duration: {(df.index.max() - df.index.min()).days} days")
print(f"  Columns: {', '.join(df.columns)}")
print(f"  Data types:\n{df.dtypes}")

# Statistical summary
print("\n[3/6] Statistical Summary:")
print(df.describe())

# Missing values #
print("\n[4/6] Missing Values Analysis:")
missing = df.isnull().sum()
if missing.sum() == 0:
    print("  ✓ No missing values found!")
else:
    print("  Missing values:")
    for col, count in missing[missing > 0].items():
        print(f"    - {col}: {count} ({count/len(df)*100:.2f}%)")

# Price statistics
print("\n[5/6] Price Statistics:")
print(f"  Current Price: ${df['Close'].iloc[-1]:,.2f}")
print(f"  All-Time High: ${df['High'].max():,.2f} on {df['High'].idxmax()}")
print(f"  All-Time Low: ${df['Low'].min():,.2f} on {df['Low'].idxmin()}")
print(f"  Price Range: ${df['Close'].min():,.2f} - ${df['Close'].max():,.2f}")
print(f"  Average Price: ${df['Close'].mean():,.2f}")
print(f"  Median Price: ${df['Close'].median():,.2f}")
print(f"  Standard Deviation: ${df['Close'].std():,.2f}")

# Volume
print("\n[6/6] Volume Statistics:")
print(f"  Total Volume: {df['Volume'].sum():,.2f} BTC")
print(f"  Average Volume: {df['Volume'].mean():.4f} BTC")
print(f"  Max Volume: {df['Volume'].max():.2f} BTC")
print(f"  Days with Zero Volume: {(df['Volume'] == 0).sum():,}")

# Recent data sample
print("\n" + "="*80)
print("RECENT DATA SAMPLE (Last 10 records):")
print("="*80)
print(df.tail(10).to_string())

# Yearly 
print("\n" + "="*80)
print("YEARLY PRICE STATISTICS:")
print("="*80)
df_yearly = df.resample('YE').agg({
    'Open': 'first',
    'High': 'max',
    'Low': 'min',
    'Close': 'last',
    'Volume': 'sum'
})
print(df_yearly.to_string())

#  report
os.makedirs('reports', exist_ok=True)
with open('reports/data_summary.txt', 'w') as f:
    f.write("BITCOIN PRICE DATA EXPLORATION REPORT\n")
    f.write("="*80 + "\n\n")
    f.write(f"Generated on: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n\n")
    f.write(f"Dataset Overview:\n")
    f.write(f"  Total Records: {len(df):,}\n")
    f.write(f"  Time Range: {df.index.min()} to {df.index.max()}\n")
    f.write(f"  Duration: {(df.index.max() - df.index.min()).days} days\n\n")
    f.write(f"Price Statistics:\n")
    f.write(f"  Current Price: ${df['Close'].iloc[-1]:,.2f}\n")
    f.write(f"  All-Time High: ${df['High'].max():,.2f}\n")
    f.write(f"  All-Time Low: ${df['Low'].min():,.2f}\n")
    f.write(f"  Average Price: ${df['Close'].mean():,.2f}\n")
    f.write(f"  Median Price: ${df['Close'].median():,.2f}\n\n")
    f.write("Statistical Summary:\n")
    f.write(df.describe().to_string())

print("\n" + "="*80)
print("✓ Exploration complete! Report saved to: reports/data_summary.txt")
print("="*80)

