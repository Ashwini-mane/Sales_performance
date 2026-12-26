# Power BI Dashboard Build Guide

## Load and prepare
1. Open Power BI Desktop → Get Data → Text/CSV.
2. Load `data/sales_transactions.csv`.
3. Rename the table `sales_transactions`.
4. Set `Order_Date` to Date; `Quantity` to Whole Number; `Unit_Price`, `Sales`, `Discount`, and `Profit` to Decimal Number.
5. Add measures from `dax_measures.dax`.

## Page 1 — Executive Overview
- KPI cards: Total Sales, Total Profit, Profit Margin %, Total Orders, Average Order Value.
- Line chart: Sales by Order_Date (month).
- Clustered bar chart: Sales and Profit by Region.
- Donut chart: Sales by Category.
- Slicers: Order_Date, Region, Customer_Segment.

## Page 2 — Product Performance
- Bar chart: Sales by Category and Sub_Category.
- Bar chart: Profit by Sub_Category, sorted ascending.
- Matrix: Category → Sub_Category with Sales, Profit, Profit Margin %, Units Sold.
- Slicers: Category, Region.

## Page 3 — Discount & Customer Analysis
- Scatter chart: Discount vs Profit.
- Column chart: Sales and Profit by Customer_Segment.
- Table: Product, Sales, Discount, Profit, Profit Margin %.

## Finish
Use consistent currency and percentage formats, descriptive titles, useful tooltips, accessible contrast, and slicers that filter relevant visuals. Add findings based on actual calculations. Save as `powerbi/Sales_Performance_Dashboard.pbix`, export actual report screenshots to `images/`, and replace the preview image in the README.
