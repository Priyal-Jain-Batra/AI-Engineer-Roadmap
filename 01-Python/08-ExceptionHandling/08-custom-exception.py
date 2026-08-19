class ValueTooLowError(Exception):
    """Exception raised when an input value is below the allowed limit."""
    pass

# Usage
def check_age(age):
    if age < 18:
        raise ValueTooLowError("Age must be at least 18.")

try:
    check_age(15)
except ValueTooLowError as e:
    print(f"Caught an error: {e}")