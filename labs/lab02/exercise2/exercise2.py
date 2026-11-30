# Lab 02 Exercise 2: Kedai Order

def calculate_subtotal(item_price, quantity):
    subtotal = item_price * quantity
    return subtotal

def calculate_discount(subtotal):
    if subtotal >= 200:
        discount = subtotal * 0.15
    elif subtotal >= 100:
        discount = subtotal * 0.10
    elif subtotal >= 50:
        discount = subtotal * 0.05
    else:
        discount = 0
    return discount

def calculate_after_discount(subtotal, discount):
    return subtotal - discount

def calculate_delivery_fee(after_discount, distance_km):
    if after_discount >= 80:
        delivery_fee = 0
    elif distance_km <= 5:
        delivery_fee = 5
    else:
        delivery_fee = 5 + (distance_km - 5) * 1.50
    return delivery_fee

def calculate_total(after_discount, delivery_fee):
    total = after_discount + delivery_fee
    return total

def display_order_summary(order_number, total):
    print(f"Order {order_number}: RM{total:.2f}")

def kedai_order(item_price, quantity, distance_km, order_number):
    subtotal = calculate_subtotal(item_price, quantity)
    discount = calculate_discount(subtotal)
    after_discount = calculate_after_discount(subtotal, discount)
    delivery_fee = calculate_delivery_fee(after_discount, distance_km)
    total = calculate_total(after_discount, delivery_fee)
    display_order_summary(order_number, total)

kedai_order(12.50, 4, 8, 1)
kedai_order(35.00, 3, 8, 2)
kedai_order(18.90, 12, 6, 3)
