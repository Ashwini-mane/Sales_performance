"""
Sales Performance Analytics
Run from repository root: python python/sales_analysis.py
Input: data/sales_transactions.csv
Output: output/
"""
from pathlib import Path
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parents[1]
DATA_PATH = ROOT / "data" / "sales_transactions.csv"
OUTPUT_DIR = ROOT / "output"
OUTPUT_DIR.mkdir(exist_ok=True)

REQUIRED = {
    "Order_ID", "Order_Date", "Customer_Segment", "Region", "Category",
    "Sub_Category", "Product", "Quantity", "Unit_Price", "Sales",
    "Discount", "Profit", "Payment_Mode"
}

def load_and_validate(path):
    if not path.exists():
        raise FileNotFoundError(f"Dataset not found: {path}")
    df = pd.read_csv(path)
    missing = REQUIRED.difference(df.columns)
    if missing:
        raise ValueError(f"Missing required columns: {sorted(missing)}")
    df["Order_Date"] = pd.to_datetime(df["Order_Date"], errors="coerce")
    for col in ["Quantity", "Unit_Price", "Sales", "Discount", "Profit"]:
        df[col] = pd.to_numeric(df[col], errors="coerce")
    df = df.dropna(subset=["Order_ID", "Order_Date", "Sales", "Profit"])
    df = df.drop_duplicates().copy()
    df["Order_Month"] = df["Order_Date"].dt.to_period("M").astype(str)
    df["Profit_Margin"] = np.where(df["Sales"] != 0, df["Profit"] / df["Sales"], 0)
    return df

def main():
    df = load_and_validate(DATA_PATH)
    df.to_csv(OUTPUT_DIR / "cleaned_sales_data.csv", index=False)

    total_sales = df["Sales"].sum()
    total_profit = df["Profit"].sum()
    kpis = pd.DataFrame([{
        "Total Sales": total_sales,
        "Total Profit": total_profit,
        "Profit Margin": total_profit / total_sales if total_sales else 0,
        "Total Orders": df["Order_ID"].nunique(),
        "Units Sold": df["Quantity"].sum(),
        "Average Order Value": df.groupby("Order_ID")["Sales"].sum().mean(),
        "Average Discount": df["Discount"].mean(),
        "Rows Analyzed": len(df),
    }])
    kpis.to_csv(OUTPUT_DIR / "kpi_summary.csv", index=False)

    summaries = {
        "monthly_performance": ["Order_Month"],
        "regional_performance": ["Region"],
        "category_performance": ["Category", "Sub_Category"],
        "segment_performance": ["Customer_Segment"],
        "payment_mode_performance": ["Payment_Mode"],
    }
    for filename, group_cols in summaries.items():
        summary = df.groupby(group_cols, as_index=False).agg(
            Sales=("Sales", "sum"),
            Profit=("Profit", "sum"),
            Orders=("Order_ID", "nunique"),
            Units=("Quantity", "sum"),
        )
        summary.to_csv(OUTPUT_DIR / f"{filename}.csv", index=False)

    monthly = df.groupby("Order_Month")["Sales"].sum()
    fig, ax = plt.subplots(figsize=(10, 5))
    monthly.plot(marker="o", ax=ax)
    ax.set(title="Monthly Sales Trend", xlabel="Order Month", ylabel="Sales")
    ax.tick_params(axis="x", rotation=45)
    fig.tight_layout()
    fig.savefig(OUTPUT_DIR / "monthly_sales_trend.png", dpi=160)
    plt.close(fig)

    region = df.groupby("Region")["Sales"].sum().sort_values()
    fig, ax = plt.subplots(figsize=(8, 5))
    region.plot(kind="barh", ax=ax)
    ax.set(title="Sales by Region", xlabel="Sales", ylabel="Region")
    fig.tight_layout()
    fig.savefig(OUTPUT_DIR / "sales_by_region.png", dpi=160)
    plt.close(fig)

    category = df.groupby("Category")["Profit"].sum().sort_values()
    fig, ax = plt.subplots(figsize=(8, 5))
    category.plot(kind="bar", ax=ax)
    ax.set(title="Profit by Category", xlabel="Category", ylabel="Profit")
    fig.tight_layout()
    fig.savefig(OUTPUT_DIR / "profit_by_category.png", dpi=160)
    plt.close(fig)

    print("SALES PERFORMANCE ANALYSIS")
    print(f"Rows analyzed: {len(df):,}")
    print(f"Total sales: {total_sales:,.2f}")
    print(f"Total profit: {total_profit:,.2f}")
    print(f"Profit margin: {total_profit / total_sales:.1%}" if total_sales else "Profit margin: n/a")
    print(f"Unique orders: {df['Order_ID'].nunique():,}")
    print(f"Outputs saved to: {OUTPUT_DIR}")

if __name__ == "__main__":
    main()
