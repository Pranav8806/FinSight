from models.transaction import Expense
class Budget:

    def __init__(self, category, limit):
        if limit <= 0:
            raise ValueError("Budget limit must be positive")
        self.category = category
        self.limit = limit
        self.__expenses = []

    # Add expense
    def add_expense(self, expense):
        if not isinstance(expense, Expense):
            raise TypeError("Invalid expense")
        if expense.category != self.category:
            raise ValueError("Expense category does not match budget category")
        self.__expenses.append(expense)

    def get_expenses(self):
        return self.__expenses.copy()

    def total_spent(self):
        total = 0
        for expense in self.__expenses:
            total += expense.amount
        return total

    def remaining_budget(self):
        return self.limit - self.total_spent()

    def is_exceeded(self):
        return self.total_spent() > self.limit

    def usage_percentage(self):
        return (self.total_spent() / self.limit) * 100