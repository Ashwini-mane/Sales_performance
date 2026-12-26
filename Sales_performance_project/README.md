# Sales Performance Analytics | Python & Power BI

An end-to-end business intelligence portfolio project showing how transactional sales data can be prepared, analyzed, visualized, and translated into business recommendations using **Python, Pandas, Power BI, and DAX**.

> **Dataset note:** The included 180-row dataset is synthetic and created for reproducible portfolio practice. It does not represent a real company or real customer transactions.

## Business objective
Evaluate sales, profitability, product mix, regional performance, and discount impact to help stakeholders understand revenue drivers and potential profit-improvement opportunities.

## Tools and skills
- **Python:** Pandas, NumPy, Matplotlib
- **Power BI:** KPI reporting, data modelling, slicers, drill-down visuals
- **DAX:** revenue, profit, margin, orders, average order value, and discount measures
- **Analytics:** data cleaning, validation, exploratory data analysis, trend analysis, segmentation, profitability analysis
- **Business communication:** KPI reporting, insight generation, recommendations

## Repository structure
```text
Sales_performance/
├── data/sales_transactions.csv
├── python/sales_analysis.py
├── powerbi/dax_measures.dax
├── powerbi/dashboard_build_guide.md
├── images/sales_dashboard_preview.png
├── output/                  # generated locally by the Python script
├── requirements.txt
├── .gitignore
└── README.md
```

## Dashboard preview
This is a **portfolio dashboard design preview**, not a screenshot exported from Power BI Desktop. Build the interactive report using the DAX measures and guide in `powerbi/`.

![Sales performance dashboard preview](images/sales_dashboard_preview.png)

## Analysis workflow
1. Load transaction-level CSV data.
2. Validate required columns, data types, missing values, and duplicate records.
3. Derive order month and profit margin.
4. Calculate sales, profit, profit margin, orders, units sold, average order value, and average discount.
5. Analyze monthly trends, region performance, category/sub-category performance, customer segments, and discount impact.
6. Export clean data and summary tables for Power BI.

## Run the Python analysis
Python 3.10+ recommended.

```bash
python -m venv .venv
```

Windows:
```bash
.venv\Scripts\activate
```

macOS/Linux:
```bash
source .venv/bin/activate
```

Install dependencies and run from the repository root:
```bash
pip install -r requirements.txt
python python/sales_analysis.py
```

The script creates an `output/` folder containing cleaned data, KPI summaries, grouped analysis tables, and PNG charts.

## Build the Power BI report
1. Open Power BI Desktop.
2. Get Data → Text/CSV → select `data/sales_transactions.csv`.
3. Confirm `Order_Date` is Date and numeric fields have numeric data types.
4. Add measures from `powerbi/dax_measures.dax`.
5. Follow `powerbi/dashboard_build_guide.md`.
6. Save the finished report as `powerbi/Sales_Performance_Dashboard.pbix`.
7. Export actual report-page screenshots to `images/` and update this README.

## Key business questions
- How do sales and profit change month over month?
- Which regions and product categories contribute most to revenue and profit?
- Which sub-categories have weak or negative profitability?
- How does discounting relate to profit margin?
- How does average order value vary by customer segment?

## Important interpretation note
The dataset is synthetic. Numerical findings are illustrative only and must not be presented as real business results. Replace it with an authorized real-world dataset before making real business claims.

## Author
**Ashwini Mane**  
Data Analytics | Python | SQL | Power BI | Excel | Business Intelligence
