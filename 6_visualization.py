import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import warnings
warnings.filterwarnings('ignore')
import  os 
#import seaborn as sns import os as os 

# Set style
sns.set_style('darkgrid')
plt.rcParams['figure.figsize'] = (14, 8)
plt.rcParams['font.size'] = 10

print("="*80)
print("CREATING VISUALIZATIONS")
print("="*80)

# Create output directory
os.makedirs('visualizations', exist_ok=True)

# Load data
print("\n[1/8] Loading data...")
df_daily = pd.read_csv('output/btc_with_indicators.csv', parse_dates=['Timestamp'], index_col='Timestamp')
print(f"✓ Loaded {len(df_daily):,} records")

# 1. Price Trend
print("\n[2/8] Creating price trend chart...")
fig, ax = plt.subplots(figsize=(14, 6))
ax.plot(df_daily.index, df_daily['Close'], linewidth=1.5, color='#3B82F6')
ax.fill_between(df_daily.index, df_daily['Close'], alpha=0.3, color='#3B82F6')
ax.set_title('Bitcoin Price History', fontsize=16, fontweight='bold')
ax.set_xlabel('Date', fontsize=12)
ax.set_ylabel('Price (USD)', fontsize=12)
ax.grid(True, alpha=0.3)
plt.tight_layout()
plt.savefig('visualizations/1_price_trend.png', dpi=150, bbox_inches='tight')
plt.close()
print("✓ Saved: visualizations/1_price_trend.png")

# 2. Technical Indicators
print("\n[3/8] Creating technical indicators chart...")
fig, axes = plt.subplots(3, 1, figsize=(14, 10), sharex=True)

# Price with Moving Averages
df_recent = df_daily.last('365D')
axes[0].plot(df_recent.index, df_recent['Close'], label='Close', linewidth=2, color='#000000')
axes[0].plot(df_recent.index, df_recent['SMA_20'], label='SMA 20', linewidth=1.5, color='#3B82F6')
axes[0].plot(df_recent.index, df_recent['SMA_50'], label='SMA 50', linewidth=1.5, color='#10B981')
axes[0].plot(df_recent.index, df_recent['SMA_200'], label='SMA 200', linewidth=1.5, color='#EF4444')
axes[0].set_title('Bitcoin Technical Analysis (Last Year)', fontsize=14, fontweight='bold')
axes[0].set_ylabel('Price (USD)', fontsize=11)
axes[0].legend(loc='best')
axes[0].grid(True, alpha=0.3)

# RSI
axes[1].plot(df_recent.index, df_recent['RSI_14'], linewidth=1.5, color='#8B5CF6')
axes[1].axhline(y=70, color='r', linestyle='--', alpha=0.5, label='Overbought')
axes[1].axhline(y=30, color='g', linestyle='--', alpha=0.5, label='Oversold')
axes[1].fill_between(df_recent.index, 70, 100, alpha=0.1, color='red')
axes[1].fill_between(df_recent.index, 0, 30, alpha=0.1, color='green')
axes[1].set_ylabel('RSI', fontsize=11)
axes[1].legend(loc='best')
axes[1].grid(True, alpha=0.3)
axes[1].set_ylim(0, 100)

# MACD
axes[2].plot(df_recent.index, df_recent['MACD'], label='MACD', linewidth=1.5, color='#3B82F6')
axes[2].plot(df_recent.index, df_recent['MACD_Signal'], label='Signal', linewidth=1.5, color='#F59E0B')
axes[2].bar(df_recent.index, df_recent['MACD_Histogram'], label='Histogram', alpha=0.3, color='gray')
axes[2].set_ylabel('MACD', fontsize=11)
axes[2].set_xlabel('Date', fontsize=11)
axes[2].legend(loc='best')
axes[2].grid(True, alpha=0.3)

plt.tight_layout()
plt.savefig('visualizations/2_technical_indicators.png', dpi=150, bbox_inches='tight')
plt.close()
print("✓ Saved: visualizations/2_technical_indicators.png")

# 3. Volatility Analysis
print("\n[4/8] Creating volatility chart...")
fig, axes = plt.subplots(2, 1, figsize=(14, 8), sharex=True)

# Price
axes[0].plot(df_daily.index, df_daily['Close'], linewidth=1, color='#3B82F6')
axes[0].set_title('Price and Volatility Analysis', fontsize=14, fontweight='bold')
axes[0].set_ylabel('Price (USD)', fontsize=11)
axes[0].grid(True, alpha=0.3)

# Volatility
if 'Volatility_30d' in df_daily.columns:
    axes[1].plot(df_daily.index, df_daily['Volatility_30d'], linewidth=1.5, color='#EF4444', label='30-Day Volatility')
    axes[1].fill_between(df_daily.index, df_daily['Volatility_30d'], alpha=0.3, color='#EF4444')
    axes[1].set_ylabel('Annualized Volatility (%)', fontsize=11)
    axes[1].set_xlabel('Date', fontsize=11)
    axes[1].legend(loc='best')
    axes[1].grid(True, alpha=0.3)

plt.tight_layout()
plt.savefig('visualizations/3_volatility_analysis.png', dpi=150, bbox_inches='tight')
plt.close()
print("✓ Saved: visualizations/3_volatility_analysis.png")

# 4. Returns Distribution
print("\n[5/8] Creating returns distribution...")
fig, axes = plt.subplots(1, 2, figsize=(14, 5))

if 'Returns' in df_daily.columns:
    # Histogram
    axes[0].hist(df_daily['Returns'].dropna(), bins=100, edgecolor='black', alpha=0.7, color='#3B82F6')
    axes[0].set_title('Daily Returns Distribution', fontsize=12, fontweight='bold')
    axes[0].set_xlabel('Returns (%)', fontsize=11)
    axes[0].set_ylabel('Frequency', fontsize=11)
    axes[0].axvline(x=0, color='red', linestyle='--', linewidth=2)
    axes[0].grid(True, alpha=0.3)
    
    # Q-Q Plot
    from scipy import stats
    stats.probplot(df_daily['Returns'].dropna(), dist="norm", plot=axes[1])
    axes[1].set_title('Q-Q Plot (Normal Distribution)', fontsize=12, fontweight='bold')
    axes[1].grid(True, alpha=0.3)

plt.tight_layout()
plt.savefig('visualizations/4_returns_distribution.png', dpi=150, bbox_inches='tight')
plt.close()
print("✓ Saved: visualizations/4_returns_distribution.png")

# 5. Volume Analysis
print("\n[6/8] Creating volume analysis...")
fig, axes = plt.subplots(2, 1, figsize=(14, 8), sharex=True)

df_recent = df_daily.last('365D')
axes[0].plot(df_recent.index, df_recent['Close'], linewidth=1.5, color='#3B82F6')
axes[0].set_title('Price and Volume Analysis (Last Year)', fontsize=14, fontweight='bold')
axes[0].set_ylabel('Price (USD)', fontsize=11)
axes[0].grid(True, alpha=0.3)

axes[1].bar(df_recent.index, df_recent['Volume'], alpha=0.7, color='#10B981')
axes[1].set_ylabel('Volume (BTC)', fontsize=11)
axes[1].set_xlabel('Date', fontsize=11)
axes[1].grid(True, alpha=0.3)

plt.tight_layout()
plt.savefig('visualizations/5_volume_analysis.png', dpi=150, bbox_inches='tight')
plt.close()
print("✓ Saved: visualizations/5_volume_analysis.png")

# 6. Price Forecast (if available)
print("\n[7/8] Creating forecast visualization...")
try:
    df_forecast = pd.read_csv('output/price_forecast.csv', parse_dates=['Date'], index_col='Date')
    
    fig, ax = plt.subplots(figsize=(14, 6))
    
    # Historical
    historical = df_daily.last('90D')
    ax.plot(historical.index, historical['Close'], label='Historical', linewidth=2, color='#3B82F6')
    
    # Forecast
    ax.plot(df_forecast.index, df_forecast['Forecast'], label='Forecast', linewidth=2, color='#10B981', linestyle='--')
    ax.fill_between(df_forecast.index, df_forecast['Lower_Bound'], df_forecast['Upper_Bound'], alpha=0.3, color='#10B981', label='95% Confidence Interval')
    
    ax.set_title('30-Day Price Forecast (ARIMA)', fontsize=14, fontweight='bold')
    ax.set_xlabel('Date', fontsize=11)
    ax.set_ylabel('Price (USD)', fontsize=11)
    ax.legend(loc='best')
    ax.grid(True, alpha=0.3)
    
    plt.tight_layout()
    plt.savefig('visualizations/6_forecast_plot.png', dpi=150, bbox_inches='tight')
    plt.close()
    print("✓ Saved: visualizations/6_forecast_plot.png")
except:
    print("⚠ Forecast data not available. Run script 4 first.")

# 7. Correlation Heatmap
print("\n[8/8] Creating correlation heatmap...")
fig, ax = plt.subplots(figsize=(10, 8))

corr_columns = ['Open', 'High', 'Low', 'Close', 'Volume', 'Returns', 'RSI_14', 'MACD']
available_cols = [col for col in corr_columns if col in df_daily.columns]
corr_matrix = df_daily[available_cols].corr()

sns.heatmap(corr_matrix, annot=True, fmt='.2f', cmap='coolwarm', center=0, 
            square=True, linewidths=1, cbar_kws={"shrink": 0.8}, ax=ax)
ax.set_title('Correlation Matrix', fontsize=14, fontweight='bold')

plt.tight_layout()
plt.savefig('visualizations/7_correlation_heatmap.png', dpi=150, bbox_inches='tight')
plt.close()
print("✓ Saved: visualizations/7_correlation_heatmap.png")

print("\n" + "="*80)
print("✓ All visualizations created successfully!")
print("="*80)
print("\nGenerated Files:")
print("  1. visualizations/1_price_trend.png")
print("  2. visualizations/2_technical_indicators.png")
print("  3. visualizations/3_volatility_analysis.png")
print("  4. visualizations/4_returns_distribution.png")
print("  5. visualizations/5_volume_analysis.png")
print("  6. visualizations/6_forecast_plot.png")
print("  7. visualizations/7_correlation_heatmap.png")
print("="*80)

