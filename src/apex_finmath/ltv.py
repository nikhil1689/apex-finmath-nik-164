"""Loan-to-value."""


def loan_to_value_pct(loan_amount, property_value):
    """Loan-to-value ratio as a PERCENTAGE of the property value."""
    # Reject zero or negative property values.
    if property_value <= 0:
        raise ValueError("property value must be positive")

    # Convert the ratio to a percentage and round to two decimal places.
    return round(loan_amount * 100 / property_value, 2)