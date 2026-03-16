import os
import sqlite3
import matplotlib.pyplot as plt

conn = sqlite3.connect("data/ecommerce.db")
conn.row_factory = sqlite3.Row
cursor = conn.cursor()

# =====================
# REVENUE BY COUNTRY
# =====================

country_query = """
SELECT
    c.country AS country,
    ROUND(SUM(oi.unit_price * oi.quantity), 2) AS total_revenue
FROM order_items oi
JOIN orders o ON o.order_id = oi.order_id
JOIN customers c ON c.customer_id = o.customer_id
GROUP BY c.country
ORDER BY total_revenue DESC
"""

cursor.execute(country_query)
country_rows = cursor.fetchall()

countries = []
revenues = []

for row in country_rows:
    countries.append(row["country"])
    revenues.append(row["total_revenue"])

plt.figure(figsize=(10, 6))
plt.bar(countries, revenues)

plt.title("Revenue by Country")
plt.xlabel("Country")
plt.ylabel("Total Revenue")

plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("plots/revenue_by_country.png", dpi=300)
plt.show()

# =====================
# PARETO CURVE
# =====================

customer_query = """
SELECT
    c.customer_id AS customer_id,
    c.customer_name AS customer_name,
    SUM(oi.quantity * oi.unit_price) AS total_revenue
FROM order_items oi
JOIN orders o ON o.order_id = oi.order_id
JOIN customers c ON c.customer_id = o.customer_id
GROUP BY c.customer_id, c.customer_name
"""

cursor.execute(customer_query)
customer_rows = cursor.fetchall()

sorted_rows = sorted(customer_rows, key=lambda row: row["total_revenue"], reverse=True)

total_revenue_all = sum(row["total_revenue"] for row in sorted_rows)

customer_positions = []
cumulative_revenue_percent = []

cumulative_revenue = 0
customer_counter = 0

customers_for_50_percent = None
customers_for_80_percent = None

for row in sorted_rows:
    revenue = row["total_revenue"]

    cumulative_revenue += revenue
    customer_counter += 1

    cumulative_share = cumulative_revenue / total_revenue_all * 100

    customer_positions.append(customer_counter)
    cumulative_revenue_percent.append(cumulative_share)

    if cumulative_share >= 50 and customers_for_50_percent is None:
        customers_for_50_percent = customer_counter

    if cumulative_share >= 80 and customers_for_80_percent is None:
        customers_for_80_percent = customer_counter

plt.figure(figsize=(10, 6))
plt.plot(customer_positions, cumulative_revenue_percent)

plt.axhline(y=50, linestyle="--")
plt.axhline(y=80, linestyle="--")
plt.axvline(x=customers_for_50_percent, linestyle="--")
plt.axvline(x=customers_for_80_percent, linestyle="--")

plt.title("Pareto Curve - Customer Revenue Concentration")
plt.xlabel("Number of Customers")
plt.ylabel("Cumulative Revenue (%)")

plt.tight_layout()
plt.savefig("plots/pareto_curve.png", dpi=300)
plt.show()

conn.close()