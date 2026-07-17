class Calculator:
    def add(self, a, b):
        return a + b

    def subtract(self, a, b):
        if a < b:
            raise ValueError("Subtraction would result in a negative value.")
        return a - b

    def multiply(self, a, b):
        return a * b

    def divide(self, a, b):
        if b == 0:
            raise ValueError("Cannot divide by zero.")
        return a / b