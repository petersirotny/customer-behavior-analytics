 SELECT
    p.product_name AS product_name,
    p.category AS category,
    SUM(oi.quantity) AS total_quantity_sold,
    ROUND(SUM(oi.quantity * oi.unit_price), 2) AS total_revenue,
    COUNT(DISTINCT oi.order_id) AS total_orders,
    ROUND(SUM(oi.quantity * oi.unit_price) * 1.0 / COUNT(DISTINCT oi.order_id), 2) AS avg_revenue_per_order
FROM order_items oi 
JOIN products p ON p.product_id = oi.product_id
GROUP BY p.product_name, p.category
ORDER BY total_revenue DESC;