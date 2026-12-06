
import pandas as pd
from pathlib import Path

# Project directory
PROJECT_DIR = Path(__file__).resolve().parent.parent

# Load cleaned dataset
df = pd.read_csv(PROJECT_DIR / "data" / "cleaned_sales_data.csv")

print("SALES DATA ANALYSIS")
print("-------------------")

# 1. Total Revenue
total_revenue = df["Revenue"].sum()
print("\nTotal Revenue:", total_revenue)

# 2. Total Quantity Sold
total_quantity = df["Quantity"].sum()
print("Total Quantity Sold:", total_quantity)

# 3. Best Selling Product
best_product = df.groupby("Product")["Quantity"].sum().idxmax()
print("Best Selling Product:", best_product)

# 4. Highest Revenue Product
highest_revenue_product = df.groupby("Product")["Revenue"].sum().idxmax()
print("Highest Revenue Product:", highest_revenue_product)

# 5. Category-wise Revenue
category_sales = df.groupby("Category")["Revenue"].sum()
print("\nCategory-wise Revenue:")
print(category_sales)

# 6. Region-wise Revenue
region_sales = df.groupby("Region")["Revenue"].sum()
print("\nRegion-wise Revenue:")
print(region_sales)

# 7. Monthly Revenue
df["Date"] = pd.to_datetime(df["Date"])
monthly_sales = df.groupby(df["Date"].dt.to_period("M"))["Revenue"].sum()

print("\nMonthly Revenue:")
print(monthly_sales)

print("\nSales Analysis Completed!")
