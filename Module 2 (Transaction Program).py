# Numeric variables
price = 24.99
quantity = 3
tax_rate = 0.08
# Arithmetic operations
subtotal = price * quantity
tax = subtotal * tax_rate
total = subtotal + tax
# String variable and manipulation
customer_name = "John Doe"
formatted_name = customer_name.title()
first_name = customer_name[:4].title()
introduction = "Good morning, " + formatted_name + "!"
# Boolean expression
budget = 80.00
within_budget = total <= budget
# Descriptive output
print(introduction)
print(f"Your first name is {first_name}.")
print(f"You bought {quantity} items at ${price} each.")
print(f"Your subtotal is ${subtotal:.2f}.")
print(f"Your tax is ${tax:.2f}.")
print(f"Your total is ${total:.2f}.")
print(f"Your total is within your budget of ${budget}: {within_budget}")
