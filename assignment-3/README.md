# Assignment 3 — Business Data Analysis Using SQL

**Open the live HTML report:** https://arunkumarkathiravan.github.io/CODOMAX/assignment-3/report.html

An original MySQL 8+ analysis of a **synthetic** shop dataset. The four tables represent customers, products, orders, and order items. Historical sale prices are stored on order items, so later changes to a product's current price do not rewrite revenue.

## Run in MySQL

Create a database, select it, then execute the scripts in order with MySQL Workbench, VS Code, or the MySQL CLI:

```sql
CREATE DATABASE business_analysis;
USE business_analysis;
```

1. `01_schema.sql` creates the tables, keys, and validation constraints.
2. `02_seed.sql` imports the sample customers, products, orders, and order items.
3. `03_analysis.sql` contains seven analysis queries. Run them individually to inspect each result.

The seed script is intended for an empty database; rerunning it without clearing tables will produce primary-key errors. All money amounts are sample currency units. Cancelled orders are excluded from revenue. A customer with no completed orders remains visible in the customer report with zero revenue.

## Findings from the sample data

There are 8 orders: 7 completed and 1 cancelled. Completed revenue is **6,130.00**, and the average completed order value is **875.71**. Revenue is **1,680.00 in January**, **1,780.00 in February**, and **2,670.00 in March**; March is highest but the three-month series is too short to establish a long-term trend. Electronics is the highest-revenue category at **3,800.00**. Bala is the highest-revenue customer at **2,620.00**. Esha has no orders and appears in the customer report with zero revenue.

See the [HTML report](report.html) for tables and interpretation. The figures come from the synthetic seed data and are not actual business performance.
