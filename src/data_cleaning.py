
import pandas as pd
from pathlib import Path

# Get project root directory
PROJECT_DIR = Path(__file__).resolve().parent.parent

# Dataset path
DATA_FILE = PROJECT_DIR / "data" / "sales_data.csv"

# Load dataset
df = pd.read_csv(DATA_FILE)

print("SALES DATA CLEANING")
print("-------------------")

# 1. Display first 5 rows
print("\nFirst 5 rows:")
print(df.head())

# 2. Check dataset information
print("\nDataset Information:")
print(df.info())

# 3. Check missing values
print("\nMissing Values:")
print(df.isnull().sum())

# 4. Check duplicate rows
print("\nDuplicate Rows:")
print(df.duplicated().sum())

# 5. Convert Date column
df["Date"] = pd.to_datetime(df["Date"])

# 6. Create Revenue column
df["Revenue"] = df["Quantity"] * df["Price"]

# 7. Display cleaned dataset
print("\nCleaned Dataset:")
print(df.head())

OUTPUT_FILE = PROJECT_DIR / "data" / "cleaned_sales_data.csv"

df.to_csv(OUTPUT_FILE, index=False)
