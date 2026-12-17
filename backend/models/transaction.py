from abc import ABC, abstractmethod
from datetime import datetime


class Transaction(ABC):

    def __init__(self, amount, category, description, date=None):
        if amount <= 0:
            raise ValueError("Amount must be greater than zero")
        self._amount = amount
        self._category = category
        self._description = description
        self._date = date if date else datetime.now()

    @property
    def amount(self):
        return self._amount

    @property
    def category(self):
        return self._category

    @property
    def description(self):
        return self._description

    @property
    def date(self):
        return self._date

    @abstractmethod
    def get_type(self):
        pass

    @abstractmethod
    def get_cash_flow(self):
        pass
    def __str__(self):
        return f"Amount: {self.amount}, Category: {self.category}, Description: {self.description}"


class Income(Transaction):

    def __init__(self, amount, category, description, source, date=None):
        super().__init__(amount, category, description, date)
        self.source = source

    def get_type(self):
        return "Income"

    def get_cash_flow(self):
        return self.amount


class Expense(Transaction):
    def __init__(self, amount, category, description, payment_method, date=None):
        super().__init__(amount, category, description, date)
        self.payment_method = payment_method

    def get_type(self):
        return "Expense"

    def get_cash_flow(self):
        return -self.amount