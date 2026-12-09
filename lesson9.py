# def divide_numbers(a, b):
#     try:
#         result = a / b
#         return result
#     except ZeroDivisionError:
#         return "Cannot divide by zero"


# try:
#     num1 = int(input("Enter first number: "))
#     num2 = int(input("Enter second number: "))
#     print("Result:", divide_numbers(num1, num2))
# except ValueError:
#     print("Please enter valid numbers only.")

try:
    number = int(input("Enter a number: "))

    result = number * 2

    print("Double:", result)

except ValueError:
    print("Invalid input. Please enter a number.")
