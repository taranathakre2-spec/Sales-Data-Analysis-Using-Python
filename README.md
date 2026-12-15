# Sales Data Analysis Using Python

A beginner-friendly data analytics internship project prepared as a sample submission for **AITECHGEN Technology**.

## Objective
Analyze retail-style sales records to understand revenue, order volume, product performance, category contribution, monthly trends, regional performance, payment preferences, and high-value customers.

## Tools
Python, Pandas, NumPy, Matplotlib, Seaborn, Jupyter Notebook, CSV/Excel.

## Project structure
```text
Sales_Data_Analysis_Python/
├── data/
│   ├── sales_data.csv
│   └── cleaned_sales_data.csv
├── charts/
│   ├── monthly_sales_line.png
│   ├── top_10_products.png
│   ├── category_sales_pie.png
│   ├── region_sales.png
│   ├── payment_method_distribution.png
│   └── monthly_revenue_trend.png
├── notebooks/
│   └── Sales_Data_Analysis.ipynb
├── reports/
│   ├── Sales_Data_Analysis_Report.pdf
│   └── analysis_summary.csv
├── src/
│   └── sales_analysis.py
├── requirements.txt
└── README.md
```

## Dataset
The included dataset is a **synthetic practice dataset** with 750 rows and 11 requested fields. It covers January–December 2025 and includes a small number of intentional data-quality issues (missing values, invalid date/price/quantity, and a duplicate) so the cleaning workflow can be demonstrated. It is not actual AITECHGEN or real customer data.

## Setup
1. Install Python 3.10 or newer.
2. Open this folder in VS Code or a terminal.
3. Create and activate a virtual environment (recommended).
4. Install packages:
   ```bash
   pip install -r requirements.txt
   ```
5. Run the analysis:
   ```bash
   python src/sales_analysis.py
   ```
6. Or open `notebooks/Sales_Data_Analysis.ipynb`:
   ```bash
   jupyter notebook
   ```

## Cleaning logic
- Parse dates using `pd.to_datetime(..., errors="coerce")`.
- Convert numeric columns with `pd.to_numeric`.
- Remove duplicate rows.
- Remove rows missing essential date/product/category/quantity/price values.
- Exclude non-positive quantity and unit price.
- Fill missing customer name, region, and payment method with clear fallback labels.
- Recalculate `Total Revenue = Quantity × Unit Price` to prevent incorrect source totals from affecting analysis.

## Main KPIs
- Total revenue: 120,646.62
- Unique orders: 746
- Units sold: 2,240
- Average order value: 161.72

## Charts
Six charts are provided in the `charts/` folder. The notebook also recreates them.

## Notes
The figures are based on the supplied synthetic dataset. Replace `data/sales_data.csv` with an authorized internship dataset before submitting real business conclusions. Currency is represented as generic monetary units because no currency was specified.
