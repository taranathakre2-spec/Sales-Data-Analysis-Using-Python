
"""
Sales Data Analysis Using Python
Run: pip install -r requirements.txt
     python src/sales_analysis.py
The script reads data/sales_data.csv and creates cleaned data, summary tables and charts.
"""
from pathlib import Path
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

ROOT = Path(__file__).resolve().parents[1]
DATA_FILE = ROOT / "data" / "sales_data.csv"
OUT = ROOT / "outputs"
CHARTS = OUT / "charts"
OUT.mkdir(exist_ok=True)
CHARTS.mkdir(exist_ok=True)

def load_and_clean_data(path=DATA_FILE):
    data = pd.read_csv(path)
    print("Raw shape:", data.shape)
    print("\nMissing values before cleaning:\n", data.isnull().sum())
    data["Order Date"] = pd.to_datetime(data["Order Date"], errors="coerce")
    for col in ["Quantity", "Unit Price", "Total Sales"]:
        data[col] = pd.to_numeric(data[col], errors="coerce")
    data = data.drop_duplicates()
    data = data.dropna(subset=["Order Date", "Product", "Category", "Quantity", "Unit Price"])
    data = data[(data["Quantity"] > 0) & (data["Unit Price"] > 0)]
    data["Customer Name"] = data["Customer Name"].fillna("Unknown Customer")
    data["Region"] = data["Region"].fillna("Unknown")
    data["Payment Method"] = data["Payment Method"].fillna("Unknown")
    # Recalculate revenue rather than trusting a potentially incorrect source value.
    data["Total Revenue"] = (data["Quantity"] * data["Unit Price"]).round(2)
    data["Month"] = data["Order Date"].dt.to_period("M").astype(str)
    return data

def analyze(data):
    revenue = data["Total Revenue"].sum()
    order_count = data["Order ID"].nunique()
    units = data["Quantity"].sum()
    print("\nKEY PERFORMANCE INDICATORS")
    print(f"Total revenue: {revenue:,.2f}")
    print(f"Unique orders: {order_count:,}")
    print(f"Units sold: {units:,}")
    print(f"Average order value: {revenue/order_count:,.2f}" if order_count else "Average order value: 0")
    print("\nTop products by revenue:\n", data.groupby("Product")["Total Revenue"].sum().sort_values(ascending=False).head(10))
    print("\nCategory revenue:\n", data.groupby("Category")["Total Revenue"].sum().sort_values(ascending=False))
    print("\nRegion revenue:\n", data.groupby("Region")["Total Revenue"].sum().sort_values(ascending=False))
    print("\nTop 10 customers:\n", data.groupby(["Customer ID", "Customer Name"])["Total Revenue"].sum().sort_values(ascending=False).head(10))
    return revenue, order_count, units

def make_charts(data):
    sns.set_theme(style="whitegrid")
    monthly = data.groupby("Month")["Total Revenue"].sum().sort_index()
    plt.figure(figsize=(10, 5)); monthly.plot(marker="o")
    plt.title("Monthly Revenue Trend"); plt.xlabel("Month"); plt.ylabel("Revenue")
    plt.tight_layout(); plt.savefig(CHARTS/"monthly_revenue.png", dpi=160); plt.close()

    top = data.groupby("Product")["Total Revenue"].sum().nlargest(10).sort_values()
    plt.figure(figsize=(10, 6)); top.plot(kind="barh")
    plt.title("Top 10 Products by Revenue"); plt.xlabel("Revenue")
    plt.tight_layout(); plt.savefig(CHARTS/"top_products.png", dpi=160); plt.close()

    category = data.groupby("Category")["Total Revenue"].sum()
    plt.figure(figsize=(8, 8)); category.plot(kind="pie", autopct="%1.1f%%")
    plt.title("Category-wise Revenue Share"); plt.ylabel("")
    plt.tight_layout(); plt.savefig(CHARTS/"category_share.png", dpi=160); plt.close()

    region = data.groupby("Region")["Total Revenue"].sum().sort_values(ascending=False)
    plt.figure(figsize=(8, 5)); region.plot(kind="bar")
    plt.title("Region-wise Revenue"); plt.ylabel("Revenue")
    plt.tight_layout(); plt.savefig(CHARTS/"region_revenue.png", dpi=160); plt.close()

    payment = data["Payment Method"].value_counts()
    plt.figure(figsize=(8, 5)); payment.plot(kind="bar")
    plt.title("Orders by Payment Method"); plt.ylabel("Orders")
    plt.tight_layout(); plt.savefig(CHARTS/"payment_methods.png", dpi=160); plt.close()

if __name__ == "__main__":
    cleaned = load_and_clean_data()
    cleaned.to_csv(OUT/"cleaned_sales_data.csv", index=False)
    analyze(cleaned)
    make_charts(cleaned)
    print(f"\nDone. Outputs saved in: {OUT}")
