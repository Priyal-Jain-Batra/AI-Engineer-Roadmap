class InsufficientFundsError(Exception):
    """Raised when an account balance drops below zero."""
    pass

balance = 50
withdrawal = 100

if withdrawal > balance:
    raise InsufficientFundsError("You do not have enough money for this transaction.")
