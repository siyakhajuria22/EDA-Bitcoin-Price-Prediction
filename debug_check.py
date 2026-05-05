import os
import sys

print(\"=\"*80)
print(\"DEBUGGING YOUR SETUP\")
print(\"=\"*80)

# 1. Check current directory
print(\"
[1] Current Working Directory:\")
print(f\"  {os.getcwd()}\")

# 2. Check folder structure
print(\"
[2] Checking Folder Structure:\")
folders = ['data', 'output', 'reports', 'visualizations', 'models']
for folder in folders:
    exists = os.path.exists(folder)
    status = \"✓ EXISTS\" if exists else \"✗ MISSING\"
    print(f\"  {folder}/ - {status}\")
    if not exists:
        print(f\"    Creating {folder}/...\")
        os.makedirs(folder, exist_ok=True)

# 3. Check for data file
print(\"
[3] Checking Data File:\")
data_file = 'data/btcusd_1-min_data.csv'
if os.path.exists(data_file):
    size = os.path.getsize(data_file) / (1024**2)  # MB
    print(f\"  ✓ FOUND: {data_file}\")
    print(f\"  Size: {size:.2f} MB\")
else:
    print(f\"  ✗ NOT FOUND: {data_file}\")
    print(f\"  ⚠ ERROR: Please place your CSV file in the data/ folder!\")
    sys.exit(1)

# 4. Check Python packages
print(\"
[4] Checking Required Packages:\")
required_packages = {
    'pandas': 'pandas',
    'numpy': 'numpy',
    'matplotlib': 'matplotlib',
    'seaborn': 'seaborn',
    'statsmodels': 'statsmodels',
    'scipy': 'scipy',
    'sklearn': 'scikit-learn'
}

missing_packages = []
for package, install_name in required_packages.items():
    try:
        __import__(package)
        print(f\"  ✓ {package}\")
    except ImportError:
        print(f\"  ✗ {package} - MISSING\")
        missing_packages.append(install_name)

if missing_packages:
    print(f\"
  ⚠ Install missing packages:\")
    print(f\"  pip install {' '.join(missing_packages)}\")
    sys.exit(1)

# 5. Test simple data load
print(\"
[5] Testing Data Load:\")
try:
    import pandas as pd
    df = pd.read_csv(data_file, nrows=100)
    print(f\"  ✓ Successfully loaded {len(df)} test rows\")
    print(f\"  Columns: {', '.join(df.columns)}\")
except Exception as e:
    print(f\"  ✗ ERROR loading data: {e}\")
    sys.exit(1)

# 6. Test file creation
print(\"
[6] Testing File Creation:\")
try:
    # Test reports
    with open('reports/test_report.txt', 'w') as f:
        f.write(\"Test report
\")
    print(f\"  ✓ Can write to reports/\")
    os.remove('reports/test_report.txt')
    
    # Test output
    with open('output/test_output.csv', 'w') as f:
        f.write(\"test
\")
    print(f\"  ✓ Can write to output/\")
    os.remove('output/test_output.csv')
    
    # Test visualizations
    import matplotlib
    matplotlib.use('Agg')  # Non-interactive backend
    import matplotlib.pyplot as plt
    fig, ax = plt.subplots()
    ax.plot([1, 2, 3], [1, 2, 3])
    plt.savefig('visualizations/test_plot.png')
    plt.close()
    print(f\"  ✓ Can create visualizations/\")
    os.remove('visualizations/test_plot.png')
    
except Exception as e:
    print(f\"  ✗ ERROR creating files: {e}\")
    sys.exit(1)

print(\"
\" + \"=\"*80)
print(\"✓ ALL CHECKS PASSED!\")
print(\"=\"*80)
print(\"
Your setup is correct. Now run:\")
print(\"  python 7_complete_analysis.py\")
print(\"
Or run individual scripts:\")
print(\"  python 1_data_exploration.py\")
print(\"=\"*80)
"