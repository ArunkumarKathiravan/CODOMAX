-- Run queries individually in MySQL Workbench or VS Code.
-- 1. SELECT, WHERE, ORDER BY: completed orders in February, newest first.
SELECT order_id, customer_id, order_date, status
FROM orders
WHERE status = 'Completed' AND order_date >= '2026-02-01' AND order_date < '2026-03-01'
ORDER BY order_date DESC;

-- 2. Sales by month. Cancelled orders are excluded from revenue.
SELECT DATE_FORMAT(o.order_date, '%Y-%m') AS sales_month,
       COUNT(DISTINCT o.order_id) AS completed_orders,
       SUM(oi.quantity * oi.unit_price) AS revenue
FROM orders o
JOIN order_items oi ON oi.order_id = o.order_id
WHERE o.status = 'Completed'
GROUP BY DATE_FORMAT(o.order_date, '%Y-%m')
ORDER BY sales_month;

-- 3. Customer performance, including customers with no completed orders.
SELECT c.customer_id, c.customer_name, c.city,
       COUNT(DISTINCT o.order_id) AS completed_orders,
       COALESCE(SUM(oi.quantity * oi.unit_price), 0) AS revenue
FROM customers c
LEFT JOIN orders o ON o.customer_id = c.customer_id AND o.status = 'Completed'
LEFT JOIN order_items oi ON oi.order_id = o.order_id
GROUP BY c.customer_id, c.customer_name, c.city
ORDER BY revenue DESC, c.customer_id;

-- 4. Category sales, ranked by completed revenue.
SELECT p.category, SUM(oi.quantity) AS units_sold,
       SUM(oi.quantity * oi.unit_price) AS revenue
FROM products p
JOIN order_items oi ON oi.product_id = p.product_id
JOIN orders o ON o.order_id = oi.order_id
WHERE o.status = 'Completed'
GROUP BY p.category
ORDER BY revenue DESC;

-- 5. Top products by revenue. Historical order price is used.
SELECT p.product_name, SUM(oi.quantity) AS units_sold,
       SUM(oi.quantity * oi.unit_price) AS revenue
FROM products p
JOIN order_items oi ON oi.product_id = p.product_id
JOIN orders o ON o.order_id = oi.order_id
WHERE o.status = 'Completed'
GROUP BY p.product_id, p.product_name
ORDER BY revenue DESC, p.product_name;

-- 6. Average completed order value: first total each order, then average.
SELECT COUNT(*) AS completed_orders, ROUND(AVG(order_total), 2) AS average_order_value
FROM (
    SELECT o.order_id, SUM(oi.quantity * oi.unit_price) AS order_total
    FROM orders o
    JOIN order_items oi ON oi.order_id = o.order_id
    WHERE o.status = 'Completed'
    GROUP BY o.order_id
) AS completed_order_totals;

-- 7. Data check: all order statuses and their counts.
SELECT status, COUNT(*) AS order_count FROM orders GROUP BY status ORDER BY status;
