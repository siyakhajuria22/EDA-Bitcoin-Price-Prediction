import pandas as pd
import numpy as np
import os
from scipy import stats

print("="*80)
print("VOLATILITY ANALYSIS")
print("="*80)

# Load daily data
print("\n[1/6] Loading data...")
df = pd.read_csv('output/btc_daily.csv', parse_dates=['Timestamp'], index_col='Timestamp')
print(f"✓ Loaded {len(df):,} daily records")

# Calculate returns
print("\n[2/6] Calculating returns...")
if 'Returns' not in df.columns:
    df['Returns'] = df['Close'].pct_change() * 100
    df['Log_Returns'] = np.log(df['Close'] / df['Close'].shift(1))

df = df.dropna()
print(f"✓ Returns calculated")

# Historical Volatility
print("\n[3/6] Calculating historical volatility...")

# Daily volatility
daily_vol = df['Returns'].std()
print(f"  Daily Volatility: {daily_vol:.2f}%")

# Annualized volatility
annual_vol = daily_vol * np.sqrt(365)
print(f"  Annualized Volatility: {annual_vol:.2f}%")

# Rolling volatility
df['Volatility_30d'] = df['Returns'].rolling(window=30).std() * np.sqrt(365)
df['Volatility_90d'] = df['Returns'].rolling(window=90).std() * np.sqrt(365)

# Current volatility
current_vol_30d = df['Volatility_30d'].iloc[-1]
current_vol_90d = df['Volatility_90d'].iloc[-1]
print(f"  30-Day Rolling Volatility: {current_vol_30d:.2f}%")
print(f"  90-Day Rolling Volatility: {current_vol_90d:.2f}%")

# Value at Risk (VaR)
print("\n[4/6] Calculating Value at Risk (VaR)...")
confidence_levels = [0.95, 0.99]
var_results = {}

for conf in confidence_levels:
    var_percentile = df['Returns'].quantile(1 - conf)
    var_results[conf] = var_percentile
    print(f"  VaR at {conf*100:.0f}% confidence: {var_percentile:.2f}%")
    print(f"    (Expected max loss on bad days)")

# Conditional Value at Risk (CVaR / Expected Shortfall)
print("\n[5/6] Calculating Conditional VaR (CVaR)...")
for conf in confidence_levels:
    cvar = df['Returns'][df['Returns'] <= var_results[conf]].mean()
    print(f"  CVaR at {conf*100:.0f}% confidence: {cvar:.2f}%")
    print(f"    (Average loss when VaR is exceeded)")

# Volatility clustering analysis
print("\n[6/6] Analyzing volatility clustering...")
abs_returns = df['Returns'].abs()
autocorr = abs_returns.autocorr(lag=1)
print(f"  Autocorrelation of absolute returns: {autocorr:.4f}")
if autocorr > 0.1:
    print(f"  ✓ Significant volatility clustering detected")
else:
    print(f"  No significant volatility clustering")

# Risk-Return Analysis
print("\n" + "="*80)
print("RISK-RETURN ANALYSIS:")
print("="*80)

# Calculate for different periods
periods = {
    '30 Days': 30,
    '90 Days': 90,
    '365 Days': 365,
    'All Time': len(df)
}

for period_name, days in periods.items():
    if days <= len(df):
        period_data = df.last(f'{days}D')
        avg_return = period_data['Returns'].mean()
        vol = period_data['Returns'].std()
        sharpe = (avg_return / vol) * np.sqrt(365) if vol > 0 else 0
        max_drawdown = ((period_data['Close'].cummax() - period_data['Close']) / period_data['Close'].cummax()).max() * 100
        
        print(f"\n{period_name}:")
        print(f"  Average Daily Return: {avg_return:.2f}%")
        print(f"  Volatility: {vol:.2f}%")
        print(f"  Sharpe Ratio: {sharpe:.2f}")
        print(f"  Max Drawdown: {max_drawdown:.2f}%")

# Statistical tests
print("\n" + "="*80)
print("STATISTICAL TESTS:")
print("="*80)

# Test for normality
statistic, p_value = stats.normaltest(df['Returns'].dropna())
print(f"\nNormality Test (D'Agostino-Pearson):")
print(f"  Statistic: {statistic:.4f}")
print(f"  p-value: {p_value:.4f}")
if p_value < 0.05:
    print(f"  ⚠ Returns are NOT normally distributed")
else:
    print(f"  ✓ Returns appear normally distributed")

# Skewness and Kurtosis
skewness = stats.skew(df['Returns'].dropna())
kurtosis = stats.kurtosis(df['Returns'].dropna())
print(f"\nDistribution Characteristics:")
print(f"  Skewness: {skewness:.4f}")
if skewness > 0:
    print(f"    (Positive skew - more extreme positive returns)")
else:
    print(f"    (Negative skew - more extreme negative returns)")
print(f"  Kurtosis: {kurtosis:.4f}")
if kurtosis > 0:
    print(f"    (Fat tails - more extreme events than normal distribution)")
else:
    print(f"    (Thin tails - fewer extreme events)")

# Save volatility data
df.to_csv('output/btc_with_volatility.csv')

# Save report
os.makedirs('reports', exist_ok=True)
with open('reports/volatility_report.txt', 'w') as f:
    f.write("VOLATILITY ANALYSIS REPORT\n")
    f.write("="*80 + "\n\n")
    f.write(f"Analysis Date: {df.index[-1].strftime('%Y-%m-%d')}\n\n")
    f.write(f"Volatility Metrics:\n")
    f.write(f"  Daily Volatility: {daily_vol:.2f}%\n")
    f.write(f"  Annualized Volatility: {annual_vol:.2f}%\n")
    f.write(f"  30-Day Rolling: {current_vol_30d:.2f}%\n")
    f.write(f"  90-Day Rolling: {current_vol_90d:.2f}%\n\n")
    f.write(f"Value at Risk (VaR):\n")
    for conf in confidence_levels:
        f.write(f"  {conf*100:.0f}% VaR: {var_results[conf]:.2f}%\n")
    f.write(f"\nDistribution:\n")
    f.write(f"  Skewness: {skewness:.4f}\n")
    f.write(f"  Kurtosis: {kurtosis:.4f}\n")
    f.write(f"  Autocorrelation: {autocorr:.4f}\n")

print(f"\n✓ Volatility data saved: output/btc_with_volatility.csv")
print(f"✓ Volatility report saved: reports/volatility_report.txt")
print("="*80)

