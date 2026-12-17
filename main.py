"""
Sales Data Analysis
Beginner-friendly portfolio project using Python, Pandas, SQLite and Matplotlib.

Run:
    pip install -r requirements.txt
    python main.py
"""

from pathlib import Path
import sqlite3
import pandas as pd
import matplotlib.pyplot as plt

BASE_DIR = Path(__file__).resolve().parent
DATA_FILE = BASE_DIR / "data" / "sales_data.csv"
OUTPUT_DIR = BASE_DIR / "outputs"
DB_FILE = OUTPUT_DIR / "sales_analysis.db"

OUTPUT_DIR.mkdir(exist_ok=True)


def load_and_clean_data(file_path):
    """Load the CSV file, clean records and calculate net sales."""
    data = pd.read_csv(file_path)

    # Standardize column names and remove duplicate or incomplete records.
    data.columns = data.columns.str.strip()
    data = data.drop_duplicates()
    data = data.dropna(subset=[
        "Order_ID", "Order_Date", "Product", "Category",
        "Quantity", "Unit_Price", "Region"
    ])

    data["Order_Date"] = pd.to_datetime(data["Order_Date"], errors="coerce")
    data["Quantity"] = pd.to_numeric(data["Quantity"], errors="coerce")
    data["Unit_Price"] = pd.to_numeric(data["Unit_Price"], errors="coerce")
    data["Discount"] = pd.to_numeric(data["Discount"], errors="coerce").fillna(0)

    data = data.dropna(subset=["Order_Date", "Quantity", "Unit_Price"])
    data = data[(data["Quantity"] > 0) & (data["Unit_Price"] >= 0)]
    data = data[(data["Discount"] >= 0) & (data["Discount"] <= 1)]

    data["Gross_Sales"] = data["Quantity"] * data["Unit_Price"]
    data["Net_Sales"] = data["Gross_Sales"] * (1 - data["Discount"])
    data["Month"] = data["Order_Date"].dt.to_period("M").astype(str)

    return data


def save_to_sqlite(data):
    """Save cleaned sales records into a SQLite database."""
    with sqlite3.connect(DB_FILE) as connection:
        data.to_sql("sales", connection, if_exists="replace", index=False)


def run_sql_analysis():
    """Run SQL queries and export analytical summaries."""
    queries = {
        "monthly_sales": """
            SELECT Month, ROUND(SUM(Net_Sales), 2) AS Revenue
            FROM sales
            GROUP BY Month
            ORDER BY Month;
        """,
        "product_performance": """
            SELECT Product,
                   SUM(Quantity) AS Units_Sold,
                   ROUND(SUM(Net_Sales), 2) AS Revenue
            FROM sales
            GROUP BY Product
            ORDER BY Revenue DESC;
        """,
        "region_performance": """
            SELECT Region,
                   COUNT(DISTINCT Order_ID) AS Orders,
                   ROUND(SUM(Net_Sales), 2) AS Revenue
            FROM sales
            GROUP BY Region
            ORDER BY Revenue DESC;
        """,
        "category_performance": """
            SELECT Category,
                   ROUND(SUM(Net_Sales), 2) AS Revenue
            FROM sales
            GROUP BY Category
            ORDER BY Revenue DESC;
        """
    }

    results = {}
    with sqlite3.connect(DB_FILE) as connection:
        for name, query in queries.items():
            results[name] = pd.read_sql_query(query, connection)
            results[name].to_csv(OUTPUT_DIR / f"{name}.csv", index=False)

    return results


def create_charts(results):
    """Create charts from SQL analysis results."""
    # Monthly revenue trend
    monthly = results["monthly_sales"]
    plt.figure(figsize=(10, 5))
    plt.plot(monthly["Month"], monthly["Revenue"], marker="o")
    plt.title("Monthly Sales Revenue")
    plt.xlabel("Month")
    plt.ylabel("Revenue")
    plt.xticks(rotation=45, ha="right")
    plt.tight_layout()
    plt.savefig(OUTPUT_DIR / "monthly_sales_trend.png", dpi=150)
    plt.close()

    # Product revenue comparison
    products = results["product_performance"].sort_values("Revenue")
    plt.figure(figsize=(9, 5))
    plt.barh(products["Product"], products["Revenue"])
    plt.title("Revenue by Product")
    plt.xlabel("Revenue")
    plt.tight_layout()
    plt.savefig(OUTPUT_DIR / "product_revenue.png", dpi=150)
    plt.close()

    # Regional revenue comparison
    regions = results["region_performance"].sort_values("Revenue")
    plt.figure(figsize=(8, 5))
    plt.bar(regions["Region"], regions["Revenue"])
    plt.title("Revenue by Region")
    plt.xlabel("Region")
    plt.ylabel("Revenue")
    plt.tight_layout()
    plt.savefig(OUTPUT_DIR / "region_revenue.png", dpi=150)
    plt.close()


def print_business_summary(data, results):
    """Display key performance indicators and useful findings."""
    total_revenue = data["Net_Sales"].sum()
    total_orders = data["Order_ID"].nunique()
    total_units = data["Quantity"].sum()
    average_order_value = total_revenue / total_orders if total_orders else 0

    top_product = results["product_performance"].iloc[0]
    top_region = results["region_performance"].iloc[0]
    top_category = results["category_performance"].iloc[0]

    summary = f"""SALES DATA ANALYSIS - BUSINESS SUMMARY
======================================
Total Revenue:       {total_revenue:,.2f}
Total Orders:        {total_orders}
Units Sold:          {total_units}
Average Order Value: {average_order_value:,.2f}

Top Product by Revenue: {top_product['Product']}
Top Region by Revenue:  {top_region['Region']}
Top Category by Revenue:{top_category['Category']}
"""
    print(summary)
    (OUTPUT_DIR / "business_summary.txt").write_text(summary, encoding="utf-8")


def main():
    print("Loading and cleaning sales data...")
    sales_data = load_and_clean_data(DATA_FILE)

    print("Saving cleaned data to SQLite...")
    sales_data.to_csv(OUTPUT_DIR / "cleaned_sales_data.csv", index=False)
    save_to_sqlite(sales_data)

    print("Running SQL analysis...")
    results = run_sql_analysis()

    print("Creating charts...")
    create_charts(results)

    print_business_summary(sales_data, results)

    print(f"\nProject completed. Check the outputs folder:\n{OUTPUT_DIR}")


if __name__ == "__main__":
    main()
