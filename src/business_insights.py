
import pandas as pd

from pathlib import Path

# Load cleaned dataset
PROJECT_DIR = Path(__file__).resolve().parent.parent

# Load cleaned dataset
df = pd.read_csv(PROJECT_DIR / "data" / "cleaned_sales_data.csv")

print("SALES BUSINESS INSIGHTS")
print("-----------------------")

# 1. Total Revenue
total_revenue = df["Revenue"].sum()
print("Total Revenue:", total_revenue)

# 2. Total Quantity Sold
total_quantity = df["Quantity"].sum()
print("Total Quantity Sold:", total_quantity)

# 3. Average Order Value
average_order_value = df["Revenue"].mean()
print("Average Order Value:", average_order_value)

# 4. Best Selling Product
product_quantity = df.groupby("Product")["Quantity"].sum()
best_selling_product = product_quantity.idxmax()
print("Best Selling Product:", best_selling_product)

# 5. Highest Revenue Product
product_revenue = df.groupby("Product")["Revenue"].sum()
highest_revenue_product = product_revenue.idxmax()
print("Highest Revenue Product:", highest_revenue_product)

# 6. Best Performing Category
category_revenue = df.groupby("Category")["Revenue"].sum()
best_category = category_revenue.idxmax()
print("Best Performing Category:", best_category)



print("\nBUSINESS RECOMMENDATIONS")
print("------------------------")

# Recommendation 1
print("1. Focus on selling:", best_selling_product)

# Recommendation 2
print("2. Promote high revenue product:", highest_revenue_product)

# Recommendation 3
print("3. Improve marketing for:", best_category)

# Recommendation 4
if average_order_value > 20000:
    print("4. Average order value is good.")
else:
    print("4. Try strategies to increase average order value.")

print("\nBusiness Insights Generated Successfully!")

