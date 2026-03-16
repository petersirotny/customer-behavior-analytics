import sqlite3

conn = sqlite3.connect("data/ecommerce.db")
conn.row_factory = sqlite3.Row
cursor = conn.cursor()

# =====================
# CUSTOMER ANALYSIS
# =====================

customer_query = """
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
GROUP BY c.customer_id, c.customer_name, c.country
"""

cursor.execute(customer_query)

customer_rows = cursor.fetchall()

top_customer_by_revenue = {"customer": None, "total_revenue": 0}
top_customer_by_avg_order_value = {"customer": None, "avg_order_value": 0}
customer_with_longest_lifetime = {"customer": None, "lifetime_days": 0}
customer_behavior_segments = {
    "whale_rare_buyers": 0,
    "frequent_small_buyers": 0,
    "regular_customers": 0
}
repeat_metrics = {
    "one_time_customers": 0,
    "repeat_customers": 0,
    "repeat_rate_percent": 0
}
total_customers = 0
sorted_rows_by_customer_revenue = sorted(customer_rows, key=lambda row: row["total_revenue"], reverse=True)
top_10_customers_by_revenue = []

revenues = sorted(row["total_revenue"] for row in customer_rows)
threshold_index = int(len(revenues) * 0.75)
revenue_threshold = revenues[threshold_index]

for row in customer_rows:
    customer = row["customer_name"]
    customer_revenue = row["total_revenue"]
    avg_order_value = row["avg_order_value"]
    lifetime_days = row["customer_lifetime_days"]
    customer_orders = row["total_orders"]

    if customer_revenue > top_customer_by_revenue["total_revenue"]:
        top_customer_by_revenue["total_revenue"] = customer_revenue
        top_customer_by_revenue["customer"] = customer

    if avg_order_value > top_customer_by_avg_order_value["avg_order_value"]:
        top_customer_by_avg_order_value["avg_order_value"] = avg_order_value
        top_customer_by_avg_order_value["customer"] = customer 

    if lifetime_days > customer_with_longest_lifetime["lifetime_days"]:
        customer_with_longest_lifetime["lifetime_days"] = lifetime_days
        customer_with_longest_lifetime["customer"] = customer

    if customer_revenue > revenue_threshold and customer_orders <= 2:
        customer_behavior_segments["whale_rare_buyers"] += 1
    elif customer_revenue <= revenue_threshold and customer_orders >= 8:
        customer_behavior_segments["frequent_small_buyers"] += 1
    else:
        customer_behavior_segments["regular_customers"] += 1

    if customer_orders == 1:
        repeat_metrics["one_time_customers"] += 1
    else:
        repeat_metrics["repeat_customers"] += 1

    total_customers += 1

for row in sorted_rows_by_customer_revenue[:10]:
    customer = row["customer_name"]
    customer_revenue = row["total_revenue"]

    top_10_customers_by_revenue.append({
        "customer": customer,
        "total_revenue": customer_revenue
    })

repeat_metrics["repeat_rate_percent"] = round(repeat_metrics["repeat_customers"] / total_customers * 100.00, 2)

print("\nCUSTOMER ANALYSIS")
print("Top customer by revenue:", top_customer_by_revenue)
print("Top customer by avg order value:", top_customer_by_avg_order_value)
print("Customer with longest lifetime days:", customer_with_longest_lifetime)
print("Customer segments:", customer_behavior_segments)
print("Repeat rate:", repeat_metrics)
print("Top 10 customers by total revenue:", top_10_customers_by_revenue)    

# =====================
# COUNTRY ANALYSIS
# =====================

country_query = """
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
GROUP BY c.country
"""

cursor.execute(country_query)

country_rows = cursor.fetchall()

top_country_by_total_revenue = {"country": None, "total_revenue": 0}
top_country_by_revenue_per_customer = {"country": None, "revenue_per_customer": 0}
country_revenue_share = {}
total_revenue_all_countries = sum(row["total_revenue"] for row in country_rows)
country_efficiency = []
sorted_country_rows_by_revenue = sorted(country_rows, key=lambda row: row["total_revenue"], reverse=True)
sorted_countries_by_revenue = []

for row in country_rows:
    country = row["country"]
    country_revenue = row["total_revenue"]
    revenue_per_customer = row["revenue_per_customer"]
    avg_order_value = row["avg_order_value"]

    if country_revenue > top_country_by_total_revenue["total_revenue"]:
        top_country_by_total_revenue["total_revenue"] = country_revenue
        top_country_by_total_revenue["country"] = country 

    if revenue_per_customer > top_country_by_revenue_per_customer["revenue_per_customer"]:
        top_country_by_revenue_per_customer["revenue_per_customer"] = revenue_per_customer
        top_country_by_revenue_per_customer["country"] = country

    efficiency = round(revenue_per_customer / avg_order_value, 2)

    country_efficiency.append({
        "country": country,
        "efficiency": efficiency
    })

for row in country_rows:
    country_revenue = row["total_revenue"]
    country = row["country"]
    
    country_revenue_share[country] = round(country_revenue / total_revenue_all_countries * 100.00, 2)

for row in sorted_country_rows_by_revenue:
    country = row["country"]
    country_revenue = row["total_revenue"]

    sorted_countries_by_revenue.append({
        "country": country,
        "total_revenue": country_revenue
    })

print("\nCOUNTRY ANALYSIS") 
print("Top country by total revenue:", top_country_by_total_revenue)
print("Top country by revenue per customer:", top_country_by_revenue_per_customer)
print("Country revenue share:", country_revenue_share)
print("Country efficiency:", country_efficiency)
print("Sorted countries by revenue:", sorted_countries_by_revenue)

# =====================
# PRODUCT ANALYSIS
# =====================

product_query = """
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
ORDER BY total_revenue DESC
"""

cursor.execute(product_query)

product_rows = cursor.fetchall()

top_product_by_total_revenue = {"product": None, "total_revenue": 0}
top_product_by_quantity_sold = {"product": None, "quantity_sold": 0}
product_revenue_share = {}
top_product_per_category = {}
top_10_products_by_revenue = []
total_revenue_all_products = sum(row["total_revenue"] for row in product_rows)

for row in product_rows:
    product = row["product_name"]
    product_revenue = row["total_revenue"]
    quantity_sold = row["total_quantity_sold"]
    category = row["category"]

    if product_revenue > top_product_by_total_revenue["total_revenue"]:
        top_product_by_total_revenue["total_revenue"] = product_revenue
        top_product_by_total_revenue["product"] = product 

    if quantity_sold > top_product_by_quantity_sold["quantity_sold"]:
        top_product_by_quantity_sold["quantity_sold"] = quantity_sold
        top_product_by_quantity_sold["product"] = product

    if category not in top_product_per_category:
        top_product_per_category[category] = {
            "product": product,
            "total_revenue": product_revenue
        }
    elif product_revenue > top_product_per_category[category]["total_revenue"]:
        top_product_per_category[category]["total_revenue"] = product_revenue
        top_product_per_category[category]["product"] = product

for row in product_rows:
    product = row["product_name"]
    product_revenue = row["total_revenue"]

    product_revenue_share[product] = round(product_revenue / total_revenue_all_products * 100.00, 2)

for row in product_rows[:10]:
    product = row["product_name"]
    product_revenue = row["total_revenue"]

    top_10_products_by_revenue.append({
    "product": product,
    "total_revenue": product_revenue
    })

print("\nPRODUCT ANALYSIS")
print("Top product by total revenue:", top_product_by_total_revenue)
print("Top product by quantity sold:", top_product_by_quantity_sold)
print("Product revenue share:", product_revenue_share)
print("Top product per category by revenue:", top_product_per_category)
print("Top 10 products by revenue:", top_10_products_by_revenue)

# =====================
# PARETO ANALYSIS
# =====================

sorted_rows = sorted_rows_by_customer_revenue

total_revenue_all = sum(row["total_revenue"] for row in sorted_rows)
total_customers = len(sorted_rows)

cumulative_revenue = 0
customer_counter = 0

customers_for_50_percent = None 
customers_for_80_percent = None
percent_of_customers_for_80_percent_revenue = 0

for row in sorted_rows:
    revenue = row["total_revenue"]

    cumulative_revenue += revenue
    customer_counter += 1

    cumulative_share = cumulative_revenue / total_revenue_all

    if cumulative_share >= 0.5 and customers_for_50_percent is None:
        customers_for_50_percent = customer_counter

    if cumulative_share >= 0.8 and customers_for_80_percent is None:
        customers_for_80_percent = customer_counter

percent_of_customers_for_80_percent_revenue = round(customers_for_80_percent / total_customers * 100.00, 2)

print("\nPARETO ANALYSIS")
print("Customers generating 50% revenue:", customers_for_50_percent)
print("Customers generating 80% revenue:", customers_for_80_percent)
print("Customers generating 80% revenue (% of all):", percent_of_customers_for_80_percent_revenue)

conn.close()