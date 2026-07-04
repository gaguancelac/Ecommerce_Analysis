import sqlite3

conn = sqlite3.connect('data/ecommerce.db')

queries = [
    ("Monthly revenue trend",
     """SELECT strftime('%Y-%m', o.order_purchase_timestamp) AS month,
     COUNT(DISTINCT o.order_id) AS total_orders,
     ROUND(SUM(oi.price + oi.freight_value), 2) AS total_revenue
     FROM orders o JOIN order_items oi ON o.order_id = oi.order_id
     WHERE o.order_status = 'delivered'
     GROUP BY month ORDER BY month"""),

    ("Top 10 categories by revenue",
     """SELECT ct.product_category_name_english AS category,
     COUNT(DISTINCT o.order_id) AS total_orders,
     ROUND(SUM(oi.price), 2) AS total_revenue,
     ROUND(AVG(oi.price), 2) AS avg_price
     FROM order_items oi JOIN orders o ON oi.order_id = o.order_id
     JOIN products p ON oi.product_id = p.product_id
     JOIN categories ct ON p.product_category_name = ct.product_category_name
     WHERE o.order_status = 'delivered'
     GROUP BY category ORDER BY total_revenue DESC LIMIT 10"""),

    ("Top categories by review score",
     """SELECT ct.product_category_name_english AS category,
     COUNT(r.review_id) AS review_count,
     ROUND(AVG(r.review_score), 2) AS avg_score
     FROM reviews r JOIN orders o ON r.order_id = o.order_id
     JOIN order_items oi ON o.order_id = oi.order_id
     JOIN products p ON oi.product_id = p.product_id
     JOIN categories ct ON p.product_category_name = ct.product_category_name
     GROUP BY category HAVING COUNT(r.review_id) >= 100
     ORDER BY avg_score DESC LIMIT 10"""),

    ("Payment method breakdown",
     """SELECT payment_type, COUNT(*) AS usage_count,
     ROUND(AVG(payment_value), 2) AS avg_payment,
     ROUND(SUM(payment_value), 2) AS total_value
     FROM payments GROUP BY payment_type ORDER BY usage_count DESC"""),

    ("Avg delivery days by state",
     """SELECT c.customer_state, COUNT(*) AS orders,
     ROUND(AVG(julianday(o.order_delivered_customer_date) -
     julianday(o.order_purchase_timestamp)), 1) AS avg_delivery_days
     FROM orders o JOIN customers c ON o.customer_id = c.customer_id
     WHERE o.order_delivered_customer_date IS NOT NULL
     AND o.order_status = 'delivered'
     GROUP BY c.customer_state HAVING COUNT(*) >= 100
     ORDER BY avg_delivery_days ASC"""),

    ("Top 10 sellers by revenue with RANK",
     """SELECT rank, seller_id, total_orders, total_revenue FROM (
     SELECT s.seller_id, COUNT(DISTINCT oi.order_id) AS total_orders,
     ROUND(SUM(oi.price), 2) AS total_revenue,
     RANK() OVER (ORDER BY SUM(oi.price) DESC) AS rank
     FROM order_items oi JOIN sellers s ON oi.seller_id = s.seller_id
     GROUP BY s.seller_id) WHERE rank <= 10"""),

    ("Cumulative revenue by month",
     """SELECT month, monthly_revenue,
     ROUND(SUM(monthly_revenue) OVER (ORDER BY month), 2) AS cumulative_revenue
     FROM (SELECT strftime('%Y-%m', o.order_purchase_timestamp) AS month,
     ROUND(SUM(oi.price + oi.freight_value), 2) AS monthly_revenue
     FROM orders o JOIN order_items oi ON o.order_id = oi.order_id
     WHERE o.order_status = 'delivered' GROUP BY month) ORDER BY month"""),

    ("Customer order frequency",
     """SELECT order_count, COUNT(*) AS num_customers,
     ROUND(COUNT(*) * 100.0 / SUM(COUNT(*)) OVER (), 1) AS percentage
     FROM (SELECT c.customer_unique_id, COUNT(o.order_id) AS order_count
     FROM orders o JOIN customers c ON o.customer_id = c.customer_id
     GROUP BY c.customer_unique_id)
     GROUP BY order_count ORDER BY order_count"""),

    ("Late deliveries by state",
     """SELECT c.customer_state, COUNT(*) AS total_delivered,
     SUM(CASE WHEN o.order_delivered_customer_date > o.order_estimated_delivery_date
     THEN 1 ELSE 0 END) AS late_orders,
     ROUND(SUM(CASE WHEN o.order_delivered_customer_date > o.order_estimated_delivery_date
     THEN 1 ELSE 0 END) * 100.0 / COUNT(*), 1) AS late_pct
     FROM orders o JOIN customers c ON o.customer_id = c.customer_id
     WHERE o.order_delivered_customer_date IS NOT NULL
     AND o.order_status = 'delivered'
     GROUP BY c.customer_state HAVING COUNT(*) >= 100
     ORDER BY late_pct DESC LIMIT 10"""),

    ("Top 20 most valuable customers (RFM)",
     """SELECT c.customer_unique_id, COUNT(o.order_id) AS frequency,
     ROUND(SUM(oi.price + oi.freight_value), 2) AS monetary,
     MAX(strftime('%Y-%m-%d', o.order_purchase_timestamp)) AS last_order_date
     FROM orders o JOIN customers c ON o.customer_id = c.customer_id
     JOIN order_items oi ON o.order_id = oi.order_id
     WHERE o.order_status = 'delivered'
     GROUP BY c.customer_unique_id ORDER BY monetary DESC LIMIT 20"""),
]

output = []
for i, (title, stmt) in enumerate(queries, 1):
    output.append(f"\n{'='*60}")
    output.append(f"Query {i}: {title}")
    output.append('='*60)
    cur = conn.execute(stmt)
    cols = [d[0] for d in cur.description]
    rows = cur.fetchall()
    output.append(' | '.join(cols))
    output.append('-'*60)
    for r in rows:
        output.append(' | '.join(str(x) for x in r))

conn.close()
result_text = '\n'.join(output)
print(result_text)

with open('output/query_results.txt', 'w') as f:
    f.write(result_text)

print("\nDone. Results saved to output/query_results.txt")