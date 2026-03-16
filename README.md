# Customer Behavior Analytics

This project analyzes customer purchasing behavior in an e-commerce dataset using **SQL** and **Python**.
The goal is to extract useful business insights such as revenue concentration, customer segments, and product performance.

The project demonstrates a typical analytics workflow:

SQL → data aggregation → Python analysis → visualization.

---

# Dataset

The dataset represents a simplified e-commerce system containing:

* **customers**
* **orders**
* **order_items**
* **products**

These tables allow analysis of:

* customer purchasing behavior
* country-level revenue patterns
* product performance
* revenue concentration across customers

---

# Technologies Used

* **SQL** – data aggregation and metrics
* **Python**
* **SQLite**
* **Matplotlib** – data visualization

---

# Project Structure

```
customer-behavior-analytics

data/
    ecommerce.db

queries/
    customer_metrics.sql
    country_metrics.sql
    product_metrics.sql

scripts/
    analysis.py
    visuals.py

plots/
    revenue_by_country.png
    pareto_curve.png

README.md
```

---

# Analysis

The project focuses on three main analytical areas.

## Customer Analysis

Key metrics calculated:

* total revenue per customer
* average order value
* customer lifetime
* average time between orders
* repeat vs one-time customers

Customer segmentation example:

* whale rare buyers
* frequent small buyers
* regular customers

---

## Country Analysis

Country level metrics:

* total revenue
* number of customers
* average order value
* revenue per customer
* revenue share per country

---

## Product Analysis

Product performance metrics:

* total quantity sold
* total revenue
* number of orders
* average revenue per order
* top product per category

---

# Pareto Analysis

The project includes a **Pareto analysis** to examine revenue concentration among customers.

This answers questions like:

* how many customers generate 50% of revenue
* how many customers generate 80% of revenue

---

# Visualizations

## Revenue by Country

![Revenue by Country](plots/revenue_by_country.png)

## Pareto Curve

![Pareto Curve](plots/pareto_curve.png)

---

# How to Run the Project

Clone the repository:

```
git clone https://github.com/petersirotny/customer-behavior-analytics.git
```

Run the analysis script:

```
python scripts/analysis.py
```

Generate visualizations:

```
python scripts/visuals.py
```

---

# Key Insight Example

The Pareto curve shows that a relatively small group of customers generates a large portion of total revenue.
This type of analysis is commonly used to identify high-value customers and improve retention strategies.

---

# Purpose of the Project

This project was created as a **learning project** to practice:

* SQL analytics
* Python data processing
* analytical thinking
* data visualization

It demonstrates a small end-to-end analytics workflow on an e-commerce dataset.
