SELECT
    c.country AS country,
    ROUND(SUM(oi.unit_price * oi.quantity), 2) AS total_revenue,
    COUNT(DISTINCT o.order_id) AS total_orders,
    COUNT(DISTINCT o.customer_id) AS total_customers,
    ROUND(SUM(oi.unit_price * oi.quantity) * 1.0 / COUNT(DISTINCT o.order_id), 2) AS avg_order_value,
    ROUND(SUM(oi.unit_price * oi.quantity) * 1.0 / COUNT(DISTINCT o.customer_id), 2) AS revenue_per_customer
FROM order_items oi
JOIN orders o ON o.order_id = oi.order_id
JOIN customers c ON c.customer_id = o.customer_id
GROUP BY c.country;