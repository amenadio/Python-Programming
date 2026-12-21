"""
budget_calc.py
Purpose: Handles all calculation logic for the budget&me system.
Interacts with: main.py imports this module to calculate totals
and remaining budget.
Uses built-in module: math
"""
import math  # Built-in library module.
def total_spent(expenses):
    """Return the total of all expenses."""
    # expenses is a list of numbers.
    return sum(expenses)
def remaining_budget(monthly_budget, expenses):
    """Return how much money is left in the budget."""
    # Subtract total spent from the monthly budget
    return monthly_budget - total_spent(expenses)
def average_daily_spend(expenses, days=30):
    """Return average amount spent per day."""
    # Avoid dividing by zero
    if days == 0:
        return 0
    return total_spent(expenses) / days
def budget_status(monthly_budget, expenses):
    """Return a message about whether you are over or under budget."""
    remaining = remaining_budget(monthly_budget, expenses)
    # math.ceil rounds up to show a whole dollar amount.
    if remaining < 0:
        return f"Over budget by ${math.ceil(abs(remaining))}!"
    return f"You have ${math.ceil(remaining)} left."