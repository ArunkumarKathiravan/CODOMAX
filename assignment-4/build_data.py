"""Create clean Tableau-ready sales data from Assignment 3's sample records."""
import csv
import sqlite3
from pathlib import Path

ROOT = Path(__file__).resolve().parent
SQL = ROOT.parent / "assignment-3"
DATA = ROOT / "data"
DATA.mkdir(exist_ok=True)
db = sqlite3.connect(":memory:")
db.executescript((SQL / "01_schema.sql").read_text(encoding="utf-8"))
db.executescript((SQL / "02_seed.sql").read_text(encoding="utf-8"))
query = """
SELECT o.order_id, o.order_date, o.status, c.customer_id, c.customer_name,
       c.city AS region, p.product_id, p.product_name, p.category,
       oi.quantity, oi.unit_price,
       oi.quantity * oi.unit_price AS line_revenue
FROM orders o
JOIN customers c ON c.customer_id = o.customer_id
JOIN order_items oi ON oi.order_id = o.order_id
JOIN products p ON p.product_id = oi.product_id
ORDER BY o.order_date, o.order_id, p.product_id
"""
rows = db.execute(query)
fields = [column[0] for column in rows.description]
with (DATA / "sales_lines.csv").open("w", newline="", encoding="utf-8") as f:
    writer = csv.writer(f)
    writer.writerow(fields)
    writer.writerows(rows)
print(f"Wrote {DATA / 'sales_lines.csv'}")
