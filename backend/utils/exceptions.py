class FinanceError(Exception):
    """Base exception for FinSight."""
    pass


class InvalidTransactionError(FinanceError):
    pass


class InvalidAmountError(InvalidTransactionError):
    pass


class InvalidCategoryError(InvalidTransactionError):
    pass


class InvalidDateError(InvalidTransactionError):
    pass


class InvalidTransactionIdError(InvalidTransactionError):
    pass


class TransactionNotFoundError(FinanceError):
    pass


class DuplicateTransactionError(FinanceError):
    pass


class MissingRequiredFieldError(InvalidTransactionError):
    pass