import pandas as pd
import matplotlib.pyplot as plt

# Load Dataset
df = pd.read_csv(
    r"/Users/ashna/Desktop/Predictive Sales Forecast/Dataset/Sample - Superstore.csv",
    encoding="latin1"
)

print("=" * 50)
print("DATASET SHAPE")
print(df.shape)

# Convert Order Date
df["Order Date"] = pd.to_datetime(df["Order Date"])

# Monthly Sales Trend
monthly_sales = df.groupby(
    df["Order Date"].dt.to_period("M")
)["Sales"].sum()

monthly_sales.index = monthly_sales.index.astype(str)

# Top 10 States by Sales
top_states = df.groupby("State")["Sales"].sum().sort_values(ascending=False).head(10)

# Top 10 Categories by Sales
top_categories = df.groupby("Category")["Sales"].sum().sort_values(ascending=False)

# Chart 1: Monthly Sales Trend
plt.figure(figsize=(12, 6))
monthly_sales.plot()
plt.title("Monthly Sales Trend")
plt.xlabel("Month")
plt.ylabel("Sales")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("monthly_sales_trend.png")
plt.close()

# Chart 2: Top States by Sales
plt.figure(figsize=(10, 5))
top_states.plot(kind="bar")
plt.title("Top 10 States by Sales")
plt.xlabel("State")
plt.ylabel("Sales")
plt.tight_layout()
plt.savefig("top_states_sales.png")
plt.close()

# Chart 3: Sales by Category
plt.figure(figsize=(8, 5))
top_categories.plot(kind="bar")
plt.title("Sales by Category")
plt.xlabel("Category")
plt.ylabel("Sales")
plt.tight_layout()
plt.savefig("sales_by_category.png")
plt.close()

print("\nTOP 10 STATES BY SALES")
print(top_states)

print("\nSALES BY CATEGORY")
print(top_categories)

print("\nCharts Generated Successfully:")
print("- monthly_sales_trend.png")
print("- top_states_sales.png")
print("- sales_by_category.png")

print("\nPROJECT COMPLETED SUCCESSFULLY")