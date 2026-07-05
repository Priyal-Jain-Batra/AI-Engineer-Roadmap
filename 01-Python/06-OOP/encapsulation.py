class BankAccount:
    def __init__(self, name, balance):
        self.name = name 
        self.__balance = balance  # Private attribute

    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount
            print(f"Deposited: {amount}. New balance: {self.__balance}")
        else:
            print("Deposit amount must be positive.")

    def withdraw(self, amount):
        if 0 < amount <= self.__balance:
            self.__balance -= amount
            print(f"Withdrew: {amount}. New balance: {self.__balance}")
        else:
            print("Invalid withdrawal amount.")

    def show_balance(self):
        print(f"Balance: {self.__balance}")

account = BankAccount("Priyal", 5000)
account.show_balance()
account.deposit(3000)
account.withdraw(2000)
account.show_balance()
