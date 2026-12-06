
from pathlib import Path
import os
import runpy

# Get project directory
PROJECT_DIR = Path(__file__).resolve().parent

# Get source directory
SRC_DIR = PROJECT_DIR / "src"

# Set working directory to project folder
os.chdir(PROJECT_DIR)

print("=" * 45)
print("       SALES DATA ANALYSIS PROJECT")
print("=" * 45)

# Step 1: Data Cleaning
print("\nSTEP 1: DATA CLEANING")
runpy.run_path(str(SRC_DIR / "data_cleaning.py"))

# Step 2: Sales Analysis
print("\nSTEP 2: SALES ANALYSIS")
runpy.run_path(str(SRC_DIR / "analysis.py"))

# Step 3: Data Visualization
print("\nSTEP 3: DATA VISUALIZATION")
runpy.run_path(str(SRC_DIR / "visualization.py"))

# Step 4: Business Insights
print("\nSTEP 4: BUSINESS INSIGHTS")
runpy.run_path(str(SRC_DIR / "business_insights.py"))

# Step 5: Sales Report
print("\nSTEP 5: SALES REPORT GENERATION")
runpy.run_path(str(SRC_DIR / "sales_report.py"))

print("\n" + "=" * 45)
print("   SALES DATA ANALYSIS COMPLETED!")
print("=" * 45)
