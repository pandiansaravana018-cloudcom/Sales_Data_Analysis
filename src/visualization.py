
import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

# ==================================
# PROJECT DIRECTORY
# ==================================

PROJECT_DIR = Path(__file__).resolve().parent.parent

DATA_PATH = PROJECT_DIR / "data" / "cleaned_sales_data.csv"

OUTPUT_DIR = PROJECT_DIR / "outputs"
CHART_DIR = OUTPUT_DIR / "charts"

# Create charts folder automatically
CHART_DIR.mkdir(parents=True, exist_ok=True)

# Load cleaned dataset
df = pd.read_csv(DATA_PATH)

print("DATASET COLUMNS:")
print(df.columns)

print("\nFIRST 5 ROWS:")
print(df.head())

# Convert Date column into datetime
df["Date"] = pd.to_datetime(df["Date"])


# ==================================
# CHART 1: PRODUCT-WISE REVENUE
# ==================================

product_revenue = df.groupby("Product")["Revenue"].sum()

plt.figure(figsize=(8, 5))

plt.bar(product_revenue.index, product_revenue.values)

plt.title("Product-wise Revenue")
plt.xlabel("Products")
plt.ylabel("Revenue")

plt.tight_layout()

plt.savefig(CHART_DIR / "product_revenue.png")

plt.show()


# ==================================
# CHART 2: CATEGORY-WISE REVENUE
# ==================================

category_revenue = df.groupby("Category")["Revenue"].sum()

plt.figure(figsize=(7, 7))

plt.pie(
    category_revenue,
    labels=category_revenue.index,
    autopct="%1.1f%%",
    startangle=90
)

plt.title("Category-wise Revenue Distribution")

plt.tight_layout()

plt.savefig(CHART_DIR / "category_revenue.png")

plt.show()


# ==================================
# CHART 3: MONTHLY REVENUE
# ==================================

monthly_revenue = df.groupby(
    df["Date"].dt.to_period("M")
)["Revenue"].sum()

print("\nMONTHLY REVENUE:")
print(monthly_revenue)

plt.figure(figsize=(9, 5))

plt.plot(
    monthly_revenue.index.astype(str),
    monthly_revenue.values,
    marker="o",
    linewidth=2
)

plt.title("Monthly Sales Revenue Trend")
plt.xlabel("Month")
plt.ylabel("Revenue")

plt.grid(True)

plt.tight_layout()

plt.savefig(CHART_DIR / "monthly_revenue.png")

plt.show()


# ==================================
# FINAL SALES ANALYTICS DASHBOARD
# ==================================

fig, axes = plt.subplots(2, 2, figsize=(14, 9))

# Chart 1: Product Revenue
axes[0, 0].bar(
    product_revenue.index,
    product_revenue.values
)

axes[0, 0].set_title("Product-wise Revenue")
axes[0, 0].set_xlabel("Products")
axes[0, 0].set_ylabel("Revenue")


# Chart 2: Category Revenue
axes[0, 1].pie(
    category_revenue,
    labels=category_revenue.index,
    autopct="%1.1f%%"
)

axes[0, 1].set_title("Category-wise Revenue")


# Chart 3: Monthly Revenue
axes[1, 0].plot(
    monthly_revenue.index.astype(str),
    monthly_revenue.values,
    marker="o"
)

axes[1, 0].set_title("Monthly Revenue Trend")
axes[1, 0].set_xlabel("Month")
axes[1, 0].set_ylabel("Revenue")


# Hide unused fourth chart
axes[1, 1].axis("off")

# Dashboard title
fig.suptitle(
    "SALES ANALYTICS DASHBOARD",
    fontsize=18
)

plt.tight_layout()

# Save dashboard
plt.savefig(
    CHART_DIR / "sales_dashboard.png",
    dpi=300
)

plt.show()

print("\nAll charts generated successfully!")
print("Charts saved in:", CHART_DIR)
