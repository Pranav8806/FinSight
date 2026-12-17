class SavingsGoal:

    def __init__(self, name, target_amount):
        if target_amount <= 0:
            raise ValueError("Target amount must be positive")
        self.name = name
        self.target_amount = target_amount
        self.__saved_amount = 0

    def add_savings(self, amount):
        if amount <= 0:
            raise ValueError("Savings amount must be positive")
        self.__saved_amount += amount

    def get_saved_amount(self):
        return self.__saved_amount

    def remaining_amount(self):
        return max(0, self.target_amount - self.__saved_amount)

    def progress(self):
        return min(100, (self.__saved_amount / self.target_amount) * 100)

    def is_completed(self):
        return self.__saved_amount >= self.target_amount

    def __str__(self):
        return (
            f"Goal: {self.name}\n"
            f"Target Amount: {self.target_amount}\n"
            f"Saved Amount: {self.__saved_amount}\n"
            f"Remaining Amount: {self.remaining_amount()}\n"
            f"Progress: {self.progress():.2f}%"
        )