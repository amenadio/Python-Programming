# List of transactions: positive = deposit, negative = withdrawal
transactions = [500, -120, -15, -800, 250, -60]
balance = 1000
print("Processing transactions:")
print(f"Starting balance: ${balance}")
# For loop, continue and break
for amount in transactions:
    if amount == 0:
        print("Skipped a $0 transaction.")
        continue  # Skip to the next transaction
    if amount < 0 and abs(amount) > balance:
        print(f"Transaction of ${amount} would overdraw the account. Stopping.")
        break  # Stop processing - not enough money
    balance = balance + amount
    if amount > 0:
        print(f"Deposited ${amount}. New balance: ${balance}")
    else:
        print(f"Withdrew ${abs(amount)}. New balance: ${balance}")
# Conditional structure.
print(f"\nFinal balance: ${balance}")
if balance >= 1500:
    status = "Great - You are in the savings zone!"
elif balance >= 500:
    status = "Good news, John Doe - you're in the green!"
else:
    status = "Warning - Your balance is low."
print(f"Account status: {status}")
# Continuous while loop.
savings_goal = 2000
monthly_saving = 200
months = 0
print(f"\nSaving ${monthly_saving} per month to reach ${savings_goal}...")
while balance < savings_goal:
    balance = balance + monthly_saving
    months = months + 1
    print(f"Month {months}: Balance is now ${balance}")
print(f"Goal reached in {months} months!")
