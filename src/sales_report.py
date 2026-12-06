
import pandas as pd
from pathlib import Path

# Get project directory
PROJECT_DIR = Path(__file__).resolve().parent.parent

# Load cleaned dataset
df = pd.read_csv(PROJECT_DIR / "data" / "cleaned_sales_data.csv")

# Calculate business metrics
total_revenue = df["Revenue"].sum()
total_quantity = df["Quantity"].sum()
average_order_value = df["Revenue"].mean()

# Best selling product
product_quantity = df.groupby("Product")["Quantity"].sum()
best_selling_product = product_quantity.idxmax()

# Highest revenue product
product_revenue = df.groupby("Product")["Revenue"].sum()
highest_revenue_product = product_revenue.idxmax()

# Best performing category
category_revenue = df.groupby("Category")["Revenue"].sum()
best_category = category_revenue.idxmax()

# Create outputs folder automatically
OUTPUT_DIR = PROJECT_DIR / "outputs"
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

# Generate report
REPORT_PATH = OUTPUT_DIR / "sales_report.txt"

with open(REPORT_PATH, "w", encoding="utf-8") as file:

    file.write("SALES DATA ANALYSIS REPORT\n")
    file.write("==========================\n\n")

    file.write(f"Total Revenue: {total_revenue}\n")
    file.write(f"Total Quantity Sold: {total_quantity}\n")
    file.write(f"Average Order Value: {average_order_value:.2f}\n\n")

    file.write(f"Best Selling Product: {best_selling_product}\n")
    file.write(f"Highest Revenue Product: {highest_revenue_product}\n")
    file.write(f"Best Performing Category: {best_category}\n\n")

    file.write("BUSINESS RECOMMENDATIONS\n")
    file.write("========================\n")

    file.write(f"1. Focus on selling: {best_selling_product}\n")
    file.write(f"2. Promote high revenue product: {highest_revenue_product}\n")
    file.write(f"3. Improve marketing for: {best_category}\n")

    file.write("\nReport generated successfully!\n")

print("Sales report generated successfully!")
print("Report saved at:", REPORT_PATH)
