"""
Budget&Me - (Classes focus)
Two custom classes: Expense and Budget
Plus one subclass: MonthlyBudget that inherits from Budget
"""
# CLASS 1: Expense
class Expense:
    """Represents a single expense."""
    def __init__(self, title, amount):
        # Attributes to represent state
        self.title = title
        self._amount = amount  # Encapsulation: _ means "private, don't touch directly"
    # Encapsulation with a property
    @property
    def amount(self):
        """Getter: lets you read amount safely."""
        return self._amount
    @amount.setter
    def amount(self, value):
        """Setter: validates before allowing a change."""
        if value < 0:
            print("Amount can't be negative! Setting to 0.")
            value = 0
        self._amount = value
    # Behavior: method
    def __str__(self):
        """Special method: user-friendly representation."""
        return f"{self.title}: ${self.amount:.2f}"
# CLASS 2: Budget (Parent Class)
class Budget:
    """General budget"""
    def __init__(self, name, limit):
        # Constructor with parameters for initial values
        self.name = name
        self.limit = limit
        self.expenses = []  # List to hold Expense objects
    # Behavior: methods
    def add_expense(self, expense):
        """Add expense to budget."""
        self.expenses.append(expense)
    def total_spent(self):
        """Returns total expenditure"""
        return sum(exp.amount for exp in self.expenses)
    def remaining(self):
        """Returns remaining funding."""
        return self.limit - self.total_spent()
    # Special method: user-friendly representation
    def __str__(self):
        return f"Budget '{self.name}': Spent ${self.total_spent():.2f} / ${self.limit:.2f} | Left: ${self.remaining():.2f}"
# SUBCLASS: MonthlyBudget (Inheritance)
class MonthlyBudget(Budget):
    """Inherits from Budget, but adds a month and overrides behavior."""
    def __init__(self, name, limit, month):
        # Call parent constructor to initialize name, limit, expenses
        super().__init__(name, limit)
        self.month = month  # Extra attribute only for MonthlyBudget
    # Override: changes parent behavior to add a warning
    def add_expense(self, expense):
        """Override: add expense + warn if over budget."""
        super().add_expense(expense)  # Use parent's logic
        if self.remaining() < 0:
            print(f"Warning! You are over budget for {self.month} by ${abs(self.remaining()):.2f}")
    # Override: changes string representation
    def __str__(self):
        return f"[{self.month}] {super().__str__()}"
# Example Usage
if __name__ == "__main__":
    # Create Expense objects
    groceries = Expense("Groceries", 120)
    gas = Expense("Gas", 45)
    # Try encapsulation: this will trigger the setter validation
    groceries.amount = -10  # Will be set to 0 with a warning
    # Create a MonthlyBudget object (subclass)
    my_budget = MonthlyBudget("My Budget", 1000, "December")
    my_budget.add_expense(groceries)
    my_budget.add_expense(gas)
    print(my_budget)
    print(groceries)
    print(gas)