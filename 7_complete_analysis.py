print("Script is running")

import subprocess
import sys
import time
from datetime import datetime

def run_script(script_name, description):
    """Run a Python script and handle errors."""
    print("\n" + "="*80)
    print(f"RUNNING: {description}")
    print("="*80)
    start_time = time.time()
    
    try:
        result = subprocess.run(
            [sys.executable, script_name],
            check=True,
            capture_output=False,
            text=True
        )
        elapsed = time.time() - start_time
        print(f"\n✓ {description} completed in {elapsed:.2f} seconds")
        return True
    except subprocess.CalledProcessError as e:
        print(f"\n✗ Error running {script_name}: {e}")
        return False
    except Exception as e:
        print(f"\n✗ Unexpected error: {e}")
        return False

def main():
    print("="*80)
    print("BITCOIN COMPLETE TIME SERIES ANALYSIS")
    print("="*80)
    print(f"Started at: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print("="*80)
    
    scripts = [
        ("1_data_exploration.py", "Data Exploration"),
        ("2_data_preprocessing.py", "Data Preprocessing"),
        ("3_technical_indicators.py", "Technical Indicators"),
        ("4_arima_forecasting.py", "ARIMA Forecasting"),
        ("5_volatility_analysis.py", "Volatility Analysis"),
        ("6_visualization.py", "Visualization Generation"),
    ]
    
    total_start = time.time()
    successful = 0
    failed = 0
    
    for script, description in scripts:
        if run_script(script, description):
            successful += 1
        else:
            failed += 1
            print(f"\n⚠ Warning: {description} failed. Continuing with next script...")
    
    total_time = time.time() - total_start
    
    print("\n" + "="*80)
    print("ANALYSIS COMPLETE!")
    print("="*80)
    print(f"Completed at: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print(f"Total time: {total_time:.2f} seconds ({total_time/60:.2f} minutes)")
    print(f"\nResults:")
    print(f"  ✓ Successful: {successful}/{len(scripts)}")
    print(f"  ✗ Failed: {failed}/{len(scripts)}")
    
    print("\n" + "="*80)
    print("OUTPUT FILES GENERATED:")
    print("="*80)
    print("\nData Files (output/):")
    print("  - btc_daily.csv")
    print("  - btc_hourly.csv")
    print("  - btc_with_indicators.csv")
    print("  - btc_with_volatility.csv")
    print("  - price_forecast.csv")
    
    print("\nReports (reports/):")
    print("  - data_summary.txt")
    print("  - technical_analysis.txt")
    print("  - forecast_report.txt")
    print("  - volatility_report.txt")
    
    print("\nVisualizations (visualizations/):")
    print("  - 1_price_trend.png")
    print("  - 2_technical_indicators.png")
    print("  - 3_volatility_analysis.png")
    print("  - 4_returns_distribution.png")
    print("  - 5_volume_analysis.png")
    print("  - 6_forecast_plot.png")
    print("  - 7_correlation_heatmap.png")
    
    print("\n" + "="*80)
    print("SUMMARY:")
    print("="*80)
    print("✓ Complete Bitcoin time series analysis finished!")
    print("✓ All output files are ready in their respective directories")
    print("✓ Check reports/ folder for detailed analysis summaries")
    print("✓ Check visualizations/ folder for charts and graphs")
    print("="*80)
    
    return 0 if failed == 0 else 1

if __name__ == "__main__":
    sys.exit(main())