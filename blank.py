def can_withdraw(balance, amount):
    """
    Returns True only if the withdrawal is allowed.
    Full balance withdrawal is allowed. Negative amounts are rejected.
    """
    if amount < 0:
        return False
    return amount <= balance


def format_money(amount, currency):
    """
    Returns a string formatting the amount and currency,
    with the amount rounded to 2 decimals.
    e.g., format_money(10.5, "USD") -> "USD 10.50"
    """
    return f"{currency} {amount:.2f}"

