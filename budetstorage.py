"""
Budget storage
Purpose: Handles all file handling for the budgeting tool.
Interacts with: mainprogram.py imports save_budget() from this module
to save expenses to a file, keeping file logic separate from math logic.
Uses built-in modules: json, datetime
"""
import json  # Built-in module to save data as JSON
import datetime  # Built-in module to add timestamps
def save_budget(filename, monthly_budget, expenses):
    """Save budget data to a JSON file with a timestamp."""
    # Build a dictionary to save.
    data = {
        "saved_on": datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "monthly_budget": monthly_budget,
        "expenses": expenses
    }
    # Open file in write mode and dump the dictionary as JSON.
    with open(filename, 'w') as file:
        json.dump(data, file, indent=2)
    print(f"Budget saved to {filename}")
def load_budget(filename):
    """Load budget data from a JSON file and return it."""
    # Open file in read mode and load the JSON data.
    try:
        with open(filename, 'r') as file:
            return json.load(file)
    except FileNotFoundError:
        # If no file exists yet, return None so main.py can handle it.
        print(f"No saved file found: {filename}")
        return None