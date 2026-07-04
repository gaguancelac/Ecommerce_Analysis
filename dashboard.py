import sqlite3
import pandas as pd
import plotly.graph_objects as go
from plotly.subplots import make_subplots

conn = sqlite3.connect('data/ecommerce.db')

# Monthly revenue
monthly = pd.read_sql("""
    SELECT strftime('%Y-%m', o.order_purchase_timestamp) AS month,
    ROUND(SUM(oi.price + oi.freight_value), 2) AS total_revenue,
    COUNT(DISTINCT o.order_id) AS total_orders
    FROM orders o JOIN order_items oi ON o.order_id = oi.order_id
    WHERE o.order_status = 'delivered'
    GROUP BY month ORDER BY month
""", conn)

# Top categories
categories = pd.read_sql("""
    SELECT ct.product_category_name_english AS category,
    ROUND(SUM(oi.price), 2) AS total_revenue
    FROM order_items oi JOIN orders o ON oi.order_id = o.order_id
    JOIN products p ON oi.product_id = p.product_id
    JOIN categories ct ON p.product_category_name = ct.product_category_name
    WHERE o.order_status = 'delivered'
    GROUP BY category ORDER BY total_revenue DESC LIMIT 10
""", conn)

# Payment methods
payments = pd.read_sql("""
    SELECT payment_type, COUNT(*) AS usage_count,
    ROUND(SUM(payment_value), 2) AS total_value
    FROM payments GROUP BY payment_type ORDER BY usage_count DESC
""", conn)

# Delivery by state
delivery = pd.read_sql("""
    SELECT c.customer_state,
    ROUND(AVG(julianday(o.order_delivered_customer_date) -
    julianday(o.order_purchase_timestamp)), 1) AS avg_days
    FROM orders o JOIN customers c ON o.customer_id = c.customer_id
    WHERE o.order_delivered_customer_date IS NOT NULL
    AND o.order_status = 'delivered'
    GROUP BY c.customer_state HAVING COUNT(*) >= 100
    ORDER BY avg_days ASC
""", conn)

# Customer frequency
freq = pd.read_sql("""
    SELECT order_count, COUNT(*) AS num_customers
    FROM (SELECT c.customer_unique_id, COUNT(o.order_id) AS order_count
    FROM orders o JOIN customers c ON o.customer_id = c.customer_id
    GROUP BY c.customer_unique_id)
    GROUP BY order_count ORDER BY order_count LIMIT 5
""", conn)

# Cumulative revenue
cumrev = pd.read_sql("""
    SELECT month, monthly_revenue,
    ROUND(SUM(monthly_revenue) OVER (ORDER BY month), 2) AS cumulative_revenue
    FROM (SELECT strftime('%Y-%m', o.order_purchase_timestamp) AS month,
    ROUND(SUM(oi.price + oi.freight_value), 2) AS monthly_revenue
    FROM orders o JOIN order_items oi ON o.order_id = oi.order_id
    WHERE o.order_status = 'delivered' GROUP BY month) ORDER BY month
""", conn)

conn.close()

# Build dashboard
fig = make_subplots(
    rows=3, cols=2,
    subplot_titles=(
        "Monthly Revenue Trend (2016-2018)",
        "Cumulative Revenue Growth",
        "Top 10 Categories by Revenue",
        "Payment Method Breakdown",
        "Average Delivery Days by State",
        "Customer Order Frequency",
    ),
    vertical_spacing=0.12,
    horizontal_spacing=0.1,
)

# Chart 1: Monthly revenue
fig.add_trace(go.Scatter(
    x=monthly["month"], y=monthly["total_revenue"],
    mode="lines+markers", line=dict(color="#2ecc71", width=2),
    fill="tozeroy", fillcolor="rgba(46,204,113,0.1)",
    name="Revenue"
), row=1, col=1)

# Chart 2: Cumulative revenue
fig.add_trace(go.Scatter(
    x=cumrev["month"], y=cumrev["cumulative_revenue"],
    mode="lines", line=dict(color="#3498db", width=2.5),
    fill="tozeroy", fillcolor="rgba(52,152,219,0.1)",
    name="Cumulative"
), row=1, col=2)

# Chart 3: Top categories
fig.add_trace(go.Bar(
    x=categories["total_revenue"][::-1],
    y=categories["category"][::-1],
    orientation="h", marker_color="#9b59b6",
    name="Category Revenue"
), row=2, col=1)

# Chart 4: Payment methods
fig.add_trace(go.Bar(
    x=payments["payment_type"],
    y=payments["usage_count"],
    marker_color=["#e67e22", "#3498db", "#2ecc71", "#e74c3c", "#95a5a6"],
    name="Payment"
), row=2, col=2)

# Chart 5: Delivery by state
colors = ["#2ecc71" if d <= 12 else "#e67e22" if d <= 18 else "#e74c3c"
          for d in delivery["avg_days"]]
fig.add_trace(go.Bar(
    x=delivery["customer_state"], y=delivery["avg_days"],
    marker_color=colors, name="Delivery Days"
), row=3, col=1)

# Chart 6: Customer frequency
fig.add_trace(go.Bar(
    x=freq["order_count"].astype(str),
    y=freq["num_customers"],
    marker_color=["#e74c3c", "#3498db", "#3498db", "#3498db", "#3498db"],
    name="Frequency"
), row=3, col=2)

fig.update_layout(
    title=dict(
        text="<b>Olist E-Commerce Analytics Dashboard</b><br>"
             "<sup>100,000 orders · Brazil · 2016–2018</sup>",
        x=0.5, font=dict(size=20),
    ),
    height=1100,
    showlegend=False,
    paper_bgcolor="#f8f9fa",
    plot_bgcolor="#ffffff",
    font=dict(family="Arial", size=11),
)

fig.update_xaxes(showgrid=True, gridcolor="#eeeeee")
fig.update_yaxes(showgrid=True, gridcolor="#eeeeee")

fig.write_html("output/dashboard.html")
print("Dashboard saved to output/dashboard.html")
print("Open that file in your browser.")