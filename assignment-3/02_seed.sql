-- Synthetic business data. Prices in order_items are the prices paid at sale time.
INSERT INTO customers VALUES
(1, 'Asha', 'Chennai'), (2, 'Bala', 'Coimbatore'),
(3, 'Charu', 'Chennai'), (4, 'Dev', 'Madurai'), (5, 'Esha', 'Salem');

INSERT INTO products VALUES
(1, 'Notebook', 'Stationery', 80.00),
(2, 'Pen Pack', 'Stationery', 120.00),
(3, 'Desk Lamp', 'Electronics', 900.00),
(4, 'USB Drive', 'Electronics', 500.00),
(5, 'Water Bottle', 'Accessories', 350.00);

INSERT INTO orders VALUES
(101, 1, '2026-01-05', 'Completed'),
(102, 2, '2026-01-12', 'Completed'),
(103, 1, '2026-02-03', 'Completed'),
(104, 3, '2026-02-18', 'Cancelled'),
(105, 4, '2026-02-21', 'Completed'),
(106, 3, '2026-03-04', 'Completed'),
(107, 2, '2026-03-19', 'Completed'),
(108, 1, '2026-03-22', 'Completed');

INSERT INTO order_items VALUES
(101, 1, 2, 80.00), (101, 2, 1, 120.00),
(102, 3, 1, 900.00), (102, 4, 1, 500.00),
(103, 5, 2, 350.00), (103, 1, 1, 80.00),
(104, 3, 1, 900.00),
(105, 4, 2, 500.00),
(106, 2, 3, 120.00), (106, 5, 1, 350.00),
(107, 1, 4, 80.00), (107, 3, 1, 900.00),
(108, 4, 1, 500.00), (108, 2, 2, 120.00);
