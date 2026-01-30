# TASK 10: Object-Oriented Programming (OOP)

class BankAccount:
    """Base class for bank account"""

    def __init__(self, account_holder, balance=0):
        self.account_holder = account_holder
        self.__balance = balance  # Encapsulation (private attribute)

    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount
            print(f"Deposited ₹{amount}. New Balance: ₹{self.__balance}")
        else:
            print("Invalid deposit amount.")

    def withdraw(self, amount):
        if amount <= self.__balance:
            self.__balance -= amount
            print(f"Withdrawn ₹{amount}. Remaining Balance: ₹{self.__balance}")
        else:
            print("Insufficient balance.")

    def get_balance(self):
        return self.__balance


class SavingsAccount(BankAccount):
    """Child class demonstrating inheritance"""

    def __init__(self, account_holder, balance=0, interest_rate=0.05):
        super().__init__(account_holder, balance)
        self.interest_rate = interest_rate

    # Method overriding
    def deposit(self, amount):
        bonus = amount * self.interest_rate
        total = amount + bonus
        super().deposit(total)
        print(f"Interest Added: ₹{bonus}")


# Create multiple objects
account1 = BankAccount("Deepanshu Prajapati", 5000)
account2 = SavingsAccount("Amit Sharma", 3000)

# Simulate bank operations
account1.deposit(2000)
account1.withdraw(1500)

print("Account Balance:", account1.get_balance())

account2.deposit(1000)
account2.withdraw(500)

print("Savings Account Balance:", account2.get_balance())
