import urllib.request
import os

base_url = "https://raw.githubusercontent.com/rodrigo-mf/olist-ecommerce/master/data/"

files = [
    "olist_orders_dataset.csv",
    "olist_order_items_dataset.csv",
    "olist_order_payments_dataset.csv",
    "olist_order_reviews_dataset.csv",
    "olist_customers_dataset.csv",
    "olist_products_dataset.csv",
    "olist_sellers_dataset.csv",
    "olist_geolocation_dataset.csv",
    "product_category_name_translation.csv",
]

os.makedirs("data", exist_ok=True)

for f in files:
    url = base_url + f
    dest = f"data/{f}"
    print(f"Downloading {f} ...")
    try:
        urllib.request.urlretrieve(url, dest)
        print(f"  saved to {dest}")
    except Exception as e:
        print(f"  FAILED: {e}")

print("\nDone.")