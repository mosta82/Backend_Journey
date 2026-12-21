def calculate_order_total(subtotal, tax_rate=0.05, delivery_fee=60):
    tax_amount = subtotal * tax_rate
    total = subtotal + tax_amount + delivery_fee
    return total


# 1. Default values
print("Order 1:", calculate_order_total(1000))

# 2. Keyword arguments in a different order
print("Order 2:", calculate_order_total(subtotal=1000, delivery_fee=100, tax_rate=0.1))

# 3. Mix of positional and keyword arguments
print("Order 3:", calculate_order_total(500, delivery_fee=0))