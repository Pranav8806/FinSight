from models.transaction import Expense
from models.transaction import Expense


class RecurringExpense(Expense):

    def __init__(self, amount, category, description, payment_method, frequency):
        super().__init__(amount, category, description, payment_method)
        frequency = frequency.lower().strip()
        if frequency not in ["daily", "weekly", "monthly", "yearly"]:
            raise ValueError("Invalid frequency")
        self.frequency = frequency

    def get_frequency(self):
        return self.frequency

    def set_frequency(self, frequency):
        frequency = frequency.lower().strip()
        if frequency not in ["daily", "weekly", "monthly", "yearly"]:
            raise ValueError("Invalid frequency")
        self.frequency = frequency

    def get_type(self):
        return "Recurring Expense"

    def __str__(self):
        return (
            f"Type: {self.get_type()}\n"
            f"Amount: {self.amount}\n"
            f"Category: {self.category}\n"
            f"Description: {self.description}\n"
            f"Payment Method: {self.payment_method}\n"
            f"Frequency: {self.frequency}"
        )