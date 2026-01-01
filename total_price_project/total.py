def calculate_total_price(price, quantity, discount_percent):
    result_price = price * quantity
    result_discount = result_price * discount_percent / 100
    total_after_discount = result_price - result_discount
    return total_after_discount

print(calculate_total_price(20, 3, 10))
print(calculate_total_price(50, 2, 0))
print(calculate_total_price(30, 5, 20))