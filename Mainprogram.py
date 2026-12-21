"""
main.py
Purpose: Main program for the budgeting tool.
Uses budget_calc for math and "budget_file" for saving data.
"""
import budget_calc

# Import style 2: from module_name import function
from budget_calc import save_budget, load_budget
# User data.
monthly_budget = 1000
expenses = [250, 75, 120, 40]  # Rent share, groceries, gas, fun.
# Use budget_calc module for calculations.
total = budget_calc.total_spent(expenses)
remaining = budget_calc.remaining_budget(monthly_budget, expenses)
daily_avg = budget_calc.average_daily_spend(expenses)
status = budget_calc.budget_status(monthly_budget, expenses)
# Show results to the user.
print(f"Monthly Budget: ${monthly_budget}")
print(f"Total Spent: ${total}")
print(f"Remaining: ${remaining}")
print(f"Average Daily Spend: ${daily_avg:.2f}")
print(status)
# Use "budget_file" module to save results.
save_budget("budget.json", monthly_budget, expenses)
# Example of loading it back.
saved_data = load_budget("budget.json")
print("\nLoaded data:", saved_data)