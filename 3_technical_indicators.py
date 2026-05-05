import pandas as pd
import numpy as np
import os

print("="*80)
print("TECHNICAL INDICATORS CALCULATION")
print("="*80)

# Load daily data
print("\n[1/6] Loading daily data...")
df = pd.read_csv('output/btc_daily.csv', parse_dates=['Timestamp'], index_col='Timestamp')
print(f"✓ Loaded {len(df):,} daily records")

# RSI (Relative Strength Index)
print("\n[2/6] Calculating RSI...")
def calculate_rsi(data, period=14):
    delta = data.diff()
    gain = (delta.where(delta > 0, 0)).rolling(window=period).mean()
    loss = (-delta.where(delta < 0, 0)).rolling(window=period).mean()
    rs = gain / loss
    rsi = 100 - (100 / (1 + rs))
    return rsi

df['RSI_14'] = calculate_rsi(df['Close'], 14)
print(f"✓ RSI calculated")

# Moving Average Convergence Divergence
print("\n[3/6] Calculating MACD...")
df['EMA_12'] = df['Close'].ewm(span=12, adjust=False).mean()
df['EMA_26'] = df['Close'].ewm(span=26, adjust=False).mean()
df['MACD'] = df['EMA_12'] - df['EMA_26']
df['MACD_Signal'] = df['MACD'].ewm(span=9, adjust=False).mean()
df['MACD_Histogram'] = df['MACD'] - df['MACD_Signal']
print(f"✓ MACD calculated")

# Bollinger Bands
print("\n[4/6] Calculating Bollinger Bands...")
df['BB_Middle'] = df['Close'].rolling(window=20).mean()
df['BB_Std'] = df['Close'].rolling(window=20).std()
df['BB_Upper'] = df['BB_Middle'] + (df['BB_Std'] * 2)
df['BB_Lower'] = df['BB_Middle'] - (df['BB_Std'] * 2)
df['BB_Width'] = df['BB_Upper'] - df['BB_Lower']
print(f"✓ Bollinger Bands calculated")

# Additional Moving Averages
print("\n[5/6] Calculating additional indicators...")
df['SMA_20'] = df['Close'].rolling(window=20).mean()
df['SMA_50'] = df['Close'].rolling(window=50).mean()
df['SMA_200'] = df['Close'].rolling(window=200).mean()

# Average True Range (ATR)
df['High_Low'] = df['High'] - df['Low']
df['High_Close'] = abs(df['High'] - df['Close'].shift())
df['Low_Close'] = abs(df['Low'] - df['Close'].shift())
df['True_Range'] = df[['High_Low', 'High_Close', 'Low_Close']].max(axis=1)
df['ATR_14'] = df['True_Range'].rolling(window=14).mean()

# Stochastic Oscillator
low_14 = df['Low'].rolling(window=14).min()
high_14 = df['High'].rolling(window=14).max()
df['Stochastic_%K'] = ((df['Close'] - low_14) / (high_14 - low_14)) * 100
df['Stochastic_%D'] = df['Stochastic_%K'].rolling(window=3).mean()

# On-Balance Volume (OBV)
df['OBV'] = (np.sign(df['Close'].diff()) * df['Volume']).fillna(0).cumsum()

print(f"✓ All indicators calculated")

# Generate trading signals
print("\n[6/6] Generating trading signals...")

# RSI signals
df['RSI_Signal'] = 'Neutral'
df.loc[df['RSI_14'] > 70, 'RSI_Signal'] = 'Overbought'
df.loc[df['RSI_14'] < 30, 'RSI_Signal'] = 'Oversold'

# MACD signals
df['MACD_Signal_Type'] = 'Neutral'
df.loc[df['MACD'] > df['MACD_Signal'], 'MACD_Signal_Type'] = 'Bullish'
df.loc[df['MACD'] < df['MACD_Signal'], 'MACD_Signal_Type'] = 'Bearish'

# Bollinger Bands signals
df['BB_Signal'] = 'Neutral'
df.loc[df['Close'] > df['BB_Upper'], 'BB_Signal'] = 'Overbought'
df.loc[df['Close'] < df['BB_Lower'], 'BB_Signal'] = 'Oversold'

# Moving Average Crossover
df['MA_Signal'] = 'Neutral'
df.loc[(df['SMA_50'] > df['SMA_200']), 'MA_Signal'] = 'Bullish'
df.loc[(df['SMA_50'] < df['SMA_200']), 'MA_Signal'] = 'Bearish'

# Save data with indicators
df.to_csv('output/btc_with_indicators.csv')

# Current signals
latest = df.iloc[-1]

print("\n" + "="*80)
print("CURRENT TECHNICAL INDICATORS (Latest):")
print("="*80)
print(f"Date: {df.index[-1].strftime('%Y-%m-%d')}")
print(f"Close Price: ${latest['Close']:,.2f}")
print(f"\nMomentum Indicators:")
print(f"  RSI (14): {latest['RSI_14']:.2f} - {latest['RSI_Signal']}")
print(f"  Stochastic %K: {latest['Stochastic_%K']:.2f}")
print(f"  Stochastic %D: {latest['Stochastic_%D']:.2f}")
print(f"\nTrend Indicators:")
print(f"  MACD: {latest['MACD']:.2f}")
print(f"  MACD Signal: {latest['MACD_Signal']:.2f}")
print(f"  MACD Histogram: {latest['MACD_Histogram']:.2f} - {latest['MACD_Signal_Type']}")
print(f"\nMoving Averages:")
print(f"  SMA 20: ${latest['SMA_20']:,.2f}")
print(f"  SMA 50: ${latest['SMA_50']:,.2f}")
print(f"  SMA 200: ${latest['SMA_200']:,.2f}")
print(f"  MA Signal: {latest['MA_Signal']}")
print(f"\nBollinger Bands:")
print(f"  Upper: ${latest['BB_Upper']:,.2f}")
print(f"  Middle: ${latest['BB_Middle']:,.2f}")
print(f"  Lower: ${latest['BB_Lower']:,.2f}")
print(f"  Signal: {latest['BB_Signal']}")
print(f"\nVolatility:")
print(f"  ATR (14): {latest['ATR_14']:.2f}")
print(f"  BB Width: {latest['BB_Width']:.2f}")

# Save report
os.makedirs('reports', exist_ok=True)
with open('reports/technical_analysis.txt', 'w') as f:
    f.write("TECHNICAL ANALYSIS REPORT\n")
    f.write("="*80 + "\n\n")
    f.write(f"Analysis Date: {df.index[-1].strftime('%Y-%m-%d')}\n")
    f.write(f"Close Price: ${latest['Close']:,.2f}\n\n")
    f.write(f"RSI (14): {latest['RSI_14']:.2f} - {latest['RSI_Signal']}\n")
    f.write(f"MACD: {latest['MACD_Signal_Type']}\n")
    f.write(f"Bollinger Bands: {latest['BB_Signal']}\n")
    f.write(f"Moving Average: {latest['MA_Signal']}\n\n")
    f.write("Detailed Indicators:\n")
    f.write(f"  SMA 20: ${latest['SMA_20']:,.2f}\n")
    f.write(f"  SMA 50: ${latest['SMA_50']:,.2f}\n")
    f.write(f"  SMA 200: ${latest['SMA_200']:,.2f}\n")
    f.write(f"  ATR (14): {latest['ATR_14']:.2f}\n")
    f.write(f"  BB Width: {latest['BB_Width']:.2f}\n")

print(f"\n✓ Data with indicators saved: output/btc_with_indicators.csv")
print(f"✓ Technical analysis report saved: reports/technical_analysis.txt")
print("="*80)

