# Global variable(can be seen by all functions)
TAX_RATE = 0.08
def calculate_total(amount, tax_rate=TAX_RATE):
    """Calculate the total cost including tax.
    Args:
        amount (float): The original price before tax.
        tax_rate (float): The tax rate to apply. Defaults to TAX_RATE.
    Returns:
        float: The total cost after tax.
    """
    # Local variable(only exists inside this function)
    total = amount + (amount * tax_rate)
    return total
def validate_amount(value):
    """Validate that a value can be used as a dollar amount.
    Args:
        value (str): The user input to check.
    Returns:
        float: The value as a float if it is valid.
    Raises:
        ValueError: If the value is not a number or is negative.
    """
    number = float(value)
    if number < 0:
        raise ValueError("Amount cannot be negative.")
    return number
def split_bill(total, people):
    """Split a total bill evenly between people.
    Args:
        total (float): The total amount to split.
        people (int): The number of people splitting the bill.
    Returns:
        float: How much each person owes.
    """
    # This will raise "ZeroDivisionError" if people is "0"
    return total / people
def show_scope_demo():
    """Show the difference between global and local variables."""
    # Local variable(same name as global, but different value)
    TAX_RATE = 0.20
    print(f"Inside function, TAX_RATE (local) = {TAX_RATE}")
    print(f"Inside function, TAX_RATE is local, it does not change the global one.")
# main program block
print(f"Global TAX_RATE = {TAX_RATE}")
show_scope_demo()
print(f"After function, TAX_RATE (global) is still = {TAX_RATE}")
print()
try:
    # Try block for ValueError(invalid input)
    bill_input = input("Enter the bill amount: ")
    bill = validate_amount(bill_input)
    people_input = input("Enter number of people: ")
    people = int(people_input)
    total = calculate_total(bill)
    per_person = split_bill(total, people)
    print(f"\nBill before tax: ${bill:.2f}")
    print(f"Total with tax: ${total:.2f}")
    print(f"Each person owes: ${per_person:.2f}")
except ValueError:
    print("Error: Please enter a valid positive number.")
except ZeroDivisionError:
    print("Error: Number of people cannot be zero.")
except Exception as e:
    print(f"An unexpected error happened: {e}")