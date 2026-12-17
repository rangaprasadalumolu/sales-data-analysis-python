# Sales Data Analysis Project

A beginner-friendly data analytics portfolio project using Python, Pandas, SQL (SQLite) and Matplotlib.

## Project objectives

- Clean and prepare a sales transaction dataset.
- Calculate net sales after discounts.
- Store cleaned records in a SQLite database.
- Use SQL aggregation queries to analyze monthly, product, category and regional performance.
- Export summary tables and create charts.

## Tools and technologies

- Python
- Pandas
- SQL and SQLite
- Matplotlib
- CSV

## Project structure

```text
sales_data_analysis_project/
├── data/
│   └── sales_data.csv
├── outputs/
├── main.py
├── requirements.txt
└── README.md
```

## Run in VS Code

1. Install Python 3.10 or later.
2. Open this project folder in VS Code.
3. Open the VS Code terminal.
4. (Optional but recommended) Create and activate a virtual environment:

   Windows:
   ```bash
   python -m venv .venv
   .venv\Scripts\activate
   ```

5. Install the required packages:

   ```bash
   pip install -r requirements.txt
   ```

6. Run the project:

   ```bash
   python main.py
   ```

## Outputs

After running `main.py`, the `outputs` folder contains:

- `cleaned_sales_data.csv` - cleaned transaction data with calculated sales.
- `monthly_sales.csv` - monthly revenue summary.
- `product_performance.csv` - units sold and revenue by product.
- `region_performance.csv` - orders and revenue by region.
- `category_performance.csv` - revenue by category.
- `business_summary.txt` - key performance indicators and top performers.
- `monthly_sales_trend.png` - monthly revenue chart.
- `product_revenue.png` - product revenue chart.
- `region_revenue.png` - regional revenue chart.
- `sales_analysis.db` - SQLite database containing the sales table.

## Business questions answered

1. What is the total net sales revenue?
2. How many unique orders were placed?
3. Which month had the strongest sales?
4. Which product generated the highest revenue?
5. Which region generated the highest revenue?
6. Which product category contributed the most revenue?

## SQL concepts demonstrated

- `SELECT`
- `GROUP BY`
- `ORDER BY`
- `SUM`
- `COUNT(DISTINCT ...)`
- Aggregate calculations

## Dataset

The included dataset is synthetic sample data created for learning and demonstration. It does not represent real company sales.

## Suggested GitHub repository description

Sales Data Analysis using Python, Pandas, SQL (SQLite), and Matplotlib. Includes data cleaning, business KPIs, SQL analysis, and sales visualizations.
