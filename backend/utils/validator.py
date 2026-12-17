from datetime import datetime

from utils.exceptions import (
    InvalidAmountError,
    InvalidCategoryError,
    InvalidDateError,
    InvalidTransactionIdError,
    MissingRequiredFieldError
)


def validate_required_fields(**fields):
    for field_name, value in fields.items():
        if value is None or (isinstance(value, str) and not value.strip()):
            raise MissingRequiredFieldError(
                f"{field_name} is required."
            )


def validate_amount(amount):
    try:
        amount = float(amount)
    except (ValueError, TypeError):
        raise InvalidAmountError("Amount must be a valid number.")

    if amount <= 0:
        raise InvalidAmountError("Amount must be greater than zero.")

    return amount


def validate_category(category):
    if not isinstance(category, str) or not category.strip():
        raise InvalidCategoryError("Category cannot be empty.")

    return category.strip()


def validate_date(date):
    if isinstance(date, datetime):
        return date

    try:
        return datetime.strptime(date, "%Y-%m-%d")
    except (ValueError, TypeError):
        raise InvalidDateError(
            "Date must be in YYYY-MM-DD format."
        )


def validate_transaction_id(transaction_id):
    if transaction_id is None:
        raise InvalidTransactionIdError("Transaction ID is required.")

    if not isinstance(transaction_id, int) or transaction_id <= 0:
        raise InvalidTransactionIdError(
            "Transaction ID must be a positive integer."
        )

    return transaction_id