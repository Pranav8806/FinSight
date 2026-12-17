from utils.exceptions import (
    InvalidAmountError,
    InvalidCategoryError,
    InvalidDateError
)

try:
    # Some finance operation
    raise InvalidAmountError("Amount cannot be negative.")

except InvalidAmountError as e:
    print("Amount Error:", e)

except InvalidCategoryError as e:
    print("Category Error:", e)

except InvalidDateError as e:
    print("Date Error:", e)