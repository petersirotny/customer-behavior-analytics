SELECT
    c.customer_id AS customer_id,
    c.customer_name AS customer_name,
    c.country AS country,
    COUNT(DISTINCT o.order_id) AS total_orders,
    SUM(oi.quantity * oi.unit_price) AS total_revenue,
    ROUND(SUM(oi.quantity * oi.unit_price) * 1.0 / COUNT(DISTINCT o.order_id), 2) AS avg_order_value,
    julianday(MAX(o.order_date)) - julianday(MIN(o.order_date)) AS customer_lifetime_days,
    ROUND((julianday(MAX(o.order_date)) - julianday(MIN(o.order_date))) / NULLIF(COUNT(DISTINCT o.order_id) - 1, 0), 2) AS avg_days_between_orders
FROM order_items oi 
JOIN orders o ON o.order_id = oi.order_id
JOIN customers c ON c.customer_id = o.customer_id
GROUP BY c.customer_id, c.customer_name, c.country;