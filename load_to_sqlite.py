import sqlite3
import pandas as pd
from pathlib import Path

DB_PATH = Path("data/ecommerce.db")

tables = {
    "orders":       "data/olist_orders_dataset.csv",
    "order_items":  "data/olist_order_items_dataset.csv",
    "payments":     "data/olist_order_payments_dataset.csv",
    "reviews":      "data/olist_order_reviews_dataset.csv",
    "customers":    "data/olist_customers_dataset.csv",
    "products":     "data/olist_products_dataset.csv",
    "sellers":      "data/olist_sellers_dataset.csv",
    "categories":   "data/product_category_name_translation.csv",
}

conn = sqlite3.connect(DB_PATH)

for table_name, path in tables.items():
    df = pd.read_csv(path)
    df.to_sql(table_name, conn, if_exists="replace", index=False)
    print(f"Loaded {table_name}: {len(df):,} rows")

# Useful indexes
conn.execute("CREATE INDEX IF NOT EXISTS idx_orders_id ON orders(order_id)")
conn.execute("CREATE INDEX IF NOT EXISTS idx_items_order ON order_items(order_id)")
conn.execute("CREATE INDEX IF NOT EXISTS idx_payments_order ON payments(order_id)")
conn.execute("CREATE INDEX IF NOT EXISTS idx_reviews_order ON reviews(order_id)")
conn.execute("CREATE INDEX IF NOT EXISTS idx_customers_id ON customers(customer_id)")
conn.execute("CREATE INDEX IF NOT EXISTS idx_products_id ON products(product_id)")
conn.commit()
conn.close()

print(f"\nDone. Database written to {DB_PATH}")