import os
import pandas as pd
import matplotlib.pyplot as plt

DATA_FILE = "data/sample_sales.csv"
OUTPUT_DIR = "output"

def load_data(path=DATA_FILE):
    df = pd.read_csv(path, parse_dates=["date"])
    df = df.dropna().drop_duplicates()
    for col in ["quantity", "revenue_inr", "profit_inr"]:
        df[col] = pd.to_numeric(df[col], errors="coerce")
    df = df.dropna()
    df["product"] = df["product"].astype(str).str.strip()
    df["region"] = df["region"].astype(str).str.strip()
    df["month"] = df["date"].dt.to_period("M").astype(str)
    return df

def save_barh(series, title, xlabel, filename):
    plt.figure(figsize=(10, 6))
    series.plot(kind="barh")
    plt.title(title)
    plt.xlabel(xlabel)
    plt.tight_layout()
    plt.savefig(os.path.join(OUTPUT_DIR, filename))
    plt.close()

def main():
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    df = load_data()
    print(f"Total revenue (INR): {df['revenue_inr'].sum():,.0f}")
    print(f"Total profit (INR): {df['profit_inr'].sum():,.0f}")
    by_product = df.groupby("product").agg(units=("quantity", "sum"), revenue_inr=("revenue_inr", "sum"), profit_inr=("profit_inr", "sum")).sort_values("revenue_inr", ascending=False)
    print("\nProduct-wise sales:")
    print(by_product)
    by_product.to_csv(os.path.join(OUTPUT_DIR, "product_summary.csv"))
    by_region = df.groupby("region")["revenue_inr"].sum().sort_values(ascending=False)
    print("\nBest regions by revenue:")
    print(by_region)
    monthly = df.groupby("month").agg(units=("quantity", "sum"), revenue_inr=("revenue_inr", "sum")).sort_index()
    print("\nMonthly demand trend:")
    print(monthly)
    save_barh(by_product["revenue_inr"].sort_values(), "Revenue by Product", "Revenue (INR)", "revenue_by_product.png")
    save_barh(by_region.sort_values(), "Revenue by Region", "Revenue (INR)", "revenue_by_region.png")
    plt.figure(figsize=(10, 6))
    monthly["revenue_inr"].plot(kind="line", marker="o")
    plt.title("Monthly Revenue Trend")
    plt.xlabel("Month")
    plt.ylabel("Revenue (INR)")
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.savefig(os.path.join(OUTPUT_DIR, "monthly_trend.png"))
    plt.close()
    print("\nCharts and product_summary.csv saved in output/")

if __name__ == "__main__":
    main()
