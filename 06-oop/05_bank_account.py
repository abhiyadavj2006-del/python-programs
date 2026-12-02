# 05_bank_account.py
# Topic: OOP - Classes and Methods
# What it does: A BankAccount class with deposit, withdraw and show_balance
# methods, with checks so you cannot withdraw more than the balance.

class BankAccount:
    """A simple bank account with deposit and withdraw."""

    def __init__(self, owner, balance=0):
        self.owner = owner
        self.balance = balance

    def deposit(self, amount):
        """Add money to the account."""
        if amount <= 0:
            print("Deposit amount must be positive.")
            return
        self.balance += amount
        print(f"Deposited Rs. {amount}. New balance: Rs. {self.balance}")

    def withdraw(self, amount):
        """Take money out, only if enough balance is available."""
        if amount <= 0:
            print("Withdrawal amount must be positive.")
            return
        if amount > self.balance:
            print(f"Insufficient balance! You asked for Rs. {amount}, "
                  f"but only Rs. {self.balance} is available.")
            return
        self.balance -= amount
        print(f"Withdrew Rs. {amount}. New balance: Rs. {self.balance}")

    def show_balance(self):
        print(f"{self.owner}'s balance: Rs. {self.balance}")


# --- Demo (no input needed) ---
# change this value to try your own input
account = BankAccount("Abhi Yadav", 10000)
account.show_balance()

account.deposit(2500)
account.withdraw(4000)
account.withdraw(20000)   # too much -> should be rejected

print()
account.show_balance()

# Sample run (python3 05_bank_account.py):
# Abhi Yadav's balance: Rs. 10000
# Deposited Rs. 2500. New balance: Rs. 12500
# Withdrew Rs. 4000. New balance: Rs. 8500
# Insufficient balance! You asked for Rs. 20000, but only Rs. 8500 is available.
#
# Abhi Yadav's balance: Rs. 8500
