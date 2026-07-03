import urllib.request
import os

base_url = "https://raw.githubusercontent.com/Ganesh7699/Brazilian-E-Commerce-OList/main/"

files = [
    "olist_orders_dataset.csv",
    "olist_order_items_dataset.csv",
    "olist_order_payments_dataset.csv",
    "olist_order_reviews_dataset.csv",
    "olist_customers_dataset.csv",
    "olist_products_dataset.csv",
    "olist_sellers_dataset.csv",
    "product_category_name_translation.csv",
]

os.makedirs("data", exist_ok=True)

for f in files:
    url = base_url + f
    dest = f"data/{f}"
    print(f"Downloading {f} ...")
    try:
        urllib.request.urlretrieve(url, dest)
        print(f"  saved.")
    except Exception as e:
        print(f"  FAILED: {e}")

print("\nDone.")