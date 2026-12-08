def greet_user(username):
    print("Welcome,", username)


greet_user("Mostafizur")
greet_user("Backend Developer")

def add_numbers(a, b):
    return a + b


result = add_numbers(10, 20)
print("Sum:", result)

def calculate_total(price, quantity):
    total = price * quantity
    return total

total = calculate_total(10, 5)
print("Total:", total)