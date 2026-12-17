from models.transaction import Transaction
from models.transaction import Income
from models.transaction import Expense
import re
class User:
    def __init__(self,name, email,password):
        self.name=name
        self.email=email
        self.password=password
        self.__transactions = []
        self.__budgets = []
        self.__savings_goals = []
    def add_transaction(self, transaction):
        if not isinstance(transaction, Transaction):
            raise TypeError("Invalid transaction")
        self.__transactions.append(transaction)

    def get_transactions(self):
        return self.__transactions.copy()
    
    def calculate_balance(self):
        balance = 0
        for transaction in self.__transactions:
            balance += transaction.get_cash_flow()
        return balance
    
    def total_income(self):
        total = 0
        for transaction in self.__transactions:
            if isinstance(transaction, Income):
                total += transaction.amount
        return total
   
    def total_expenses(self):
        total = 0
        for transaction in self.__transactions:
            if isinstance(transaction, Expense):
                total += transaction.amount
        return total
    @classmethod
    def create_user(cls, name, email, password):
        pattern = r'^[\w.-]+@[\w.-]+\.[a-zA-Z]{2,}$'
        if not re.match(pattern, email):
            raise ValueError("Invalid email address")
        if len(password) < 8:
            raise ValueError("Password must contain at least 8 characters")
        return cls(name, email, password)