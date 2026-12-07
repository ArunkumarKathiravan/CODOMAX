# Assignment 4 — Business Intelligence Dashboard

This folder contains a Tableau-ready CSV built from Assignment 3's synthetic shop records, an interactive HTML dashboard, and instructions to recreate it in Tableau Public. The HTML dashboard is a working preview; it is **not** a Tableau workbook. A Tableau `.twbx` file and Tableau Public profile link must come from an actual Tableau Public session.

**Interactive preview:** https://arunkumarkathiravan.github.io/CODOMAX/assignment-4/dashboard.html

## Dataset

Run `python build_data.py` from this folder to regenerate `data/sales_lines.csv` from Assignment 3's SQL scripts. One row represents an order item. The CSV joins orders, customers, products, and order items; `region` is the customer's city. It includes cancelled orders for auditing, but revenue charts filter to `Completed`. `line_revenue` uses the sale-time price multiplied by quantity. Customer and order counts must use **COUNTD(customer_id)** and **COUNTD(order_id)** because one order can have multiple items.

## Tableau Public build guide

1. Sign in to Tableau Public and start a new web-authored visualization. Upload `data/sales_lines.csv` as a text data source. Check that `order_date` is a date, IDs are dimensions, and quantity, unit price, and line revenue are numeric. The source data has no nulls or duplicate order-item keys; verify this in the data preview.
2. Create a **Sales by month** sheet: filter `status` to `Completed`; put MONTH(`order_date`) on Columns and SUM(`line_revenue`) on Rows. Use bars or a line and show labels.
3. Create a **Customers** sheet: put `customer_name` on Rows, SUM(`line_revenue`) on Columns, sort descending, and keep the Completed filter. Use COUNTD(`customer_id`) for a customer count KPI.
4. Create a **Regions** sheet: put `region` on Rows and SUM(`line_revenue`) on Columns, sort descending. A bar chart is appropriate because the regions are city labels.
5. Add KPI sheets for SUM(`line_revenue`), COUNTD(`order_id`), and SUM(`line_revenue`) / COUNTD(`order_id`) as average order value, all filtered to Completed.
6. Assemble the sheets into a dashboard. Show filters for month, region, category, and customer; apply them to all relevant sheets. Enable a dashboard filter action so selecting a region or customer filters the other charts.
7. Save to Tableau Public. Download the packaged workbook (`.twbx`) and add it to this folder, then add the published Tableau URL here. Tableau Public makes the dataset and visualization public, so only the synthetic data should be used.

## Verified sample insights

Seven completed orders total 6,130.00 sample currency units, with an average order value of 875.71. March 2026 has the highest revenue at 2,670.00. Bala is the top customer at 2,620.00. Chennai has two purchasing customers, while the sample also includes Esha in Salem with no orders. The dashboard uses city as a practical region proxy; this is a tiny synthetic dataset and does not support real market conclusions.
