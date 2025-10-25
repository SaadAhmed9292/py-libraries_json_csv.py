import csv
import os

csv_filename = "products.csv"


if not os.path.exists(csv_filename):
    initial_products = [
        {"id": "1", "name": "Laptop",       "price": "750", "quantity": "5"},
        {"id": "2", "name": "Mouse",        "price": "25",  "quantity": "40"},
        {"id": "3", "name": "Smartphone",   "price": "600", "quantity": "10"},
        {"id": "4", "name": "USB Cable",    "price": "10",  "quantity": "100"}
    ]
    with open(csv_filename, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=["id", "name", "price", "quantity"])
        writer.writeheader()
        writer.writerows(initial_products)
    print(f"Created {csv_filename} with sample data.")


products = []
with open(csv_filename, "r", newline="", encoding="utf-8") as f:
    reader = csv.DictReader(f)
    for row in reader:
        
        try:
            price = float(row["price"])
        except (ValueError, KeyError):
            price = 0.0
        try:
            quantity = int(float(row["quantity"]))
        except (ValueError, KeyError):
            quantity = 0
        products.append({
            "id": row.get("id", ""),
            "name": row.get("name", ""),
            "price": price,
            "quantity": quantity
        })


total_value = 0.0
for p in products:
    total_value += p["price"] * p["quantity"]

print(f"\nTotal inventory value: {total_value}")


print("\nProducts with price > 500:")
for p in products:
    if p["price"] > 500:
        print(f"- {p['name']} (id: {p['id']}, price: {p['price']}, quantity: {p['quantity']})")


new_product = {"id": "5", "name": "Headphone", "price": "120", "quantity": "15"}
with open(csv_filename, "a", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(f, fieldnames=["id", "name", "price", "quantity"])
   
    writer.writerow(new_product)

print(f"\nAppended new product: {new_product['name']}")
