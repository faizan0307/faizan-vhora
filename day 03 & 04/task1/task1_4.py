products = {
    "Mobile": 25000,
    "Laptop": 55000,
    "Tablet": 15000,
    "Headphones": 2000
}

sorted_products = dict(sorted(products.items(), key=lambda x: x[1], reverse=True))

print(sorted_products)
