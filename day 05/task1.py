 def build_invoice(customer, *prices, **details):
    print("Customer Name:", customer)
    print("Total Amount:", sum(prices))

    print("Extra Details:")
    for key, value in details.items():
    print(key, ":", value)


