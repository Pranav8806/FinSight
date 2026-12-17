from models.transaction import Transaction, Income, Expense
class FinanceManager:
    def __init__(self):
        self.__transactions = []

    # Add transaction
    def add_transaction(self, transaction):
        if not isinstance(transaction, Transaction):
            raise TypeError("Invalid transaction")
        self.__transactions.append(transaction)

    # Retrieve all transactions
    def get_transactions(self):
        return self.__transactions.copy()

    # Update transaction
    def update_transaction(self, index, new_transaction):
        if not isinstance(new_transaction, Transaction):
            raise TypeError("Invalid transaction")
        if index < 0 or index >= len(self.__transactions):
            raise IndexError("Transaction not found")
        self.__transactions[index] = new_transaction

    # Delete transaction
    def delete_transaction(self, index):
        if index < 0 or index >= len(self.__transactions):
            raise IndexError("Transaction not found")
        del self.__transactions[index]

    # Calculate total income
    def total_income(self):
        return sum(
            transaction.amount
            for transaction in self.__transactions
            if isinstance(transaction, Income)
        )

    # Calculate total expenses
    def total_expenses(self):
        return sum(
            transaction.amount
            for transaction in self.__transactions
            if isinstance(transaction, Expense)
        )

    # Calculate net balance
    def calculate_balance(self):
        return self.total_income() - self.total_expenses()

    # Calculate savings rate
    def savings_rate(self):
        income = self.total_income()
        if income == 0:
            return 0
        savings = income - self.total_expenses()
        return (savings / income) * 100

    # Filter transactions by category
    def filter_transactions(self, category):
        category = category.strip().lower()
        return [
            transaction
            for transaction in self.__transactions
            if transaction.category.strip().lower() == category
        ]

    # Get transactions for a particular month
    def get_transactions_by_month(self, year, month):
        return [
            transaction
            for transaction in self.__transactions
            if transaction.date.year == year
            and transaction.date.month == month
        ]

    # Calculate monthly income
    def monthly_income(self, year, month):
        transactions = self.get_transactions_by_month(year, month)
        return sum(
            transaction.amount
            for transaction in transactions
            if isinstance(transaction, Income)
        )

    # Calculate monthly expenses
    def monthly_expenses(self, year, month):
        transactions = self.get_transactions_by_month(year, month)
        return sum(
            transaction.amount
            for transaction in transactions
            if isinstance(transaction, Expense)
        )

    # Calculate monthly balance
    def monthly_balance(self, year, month):
        return (
            self.monthly_income(year, month)
            - self.monthly_expenses(year, month)
        )

    # Calculate monthly savings rate
    def monthly_savings_rate(self, year, month):
        income = self.monthly_income(year, month)
        if income == 0:
            return 0
        expenses = self.monthly_expenses(year, month)
        return ((income - expenses) / income) * 100