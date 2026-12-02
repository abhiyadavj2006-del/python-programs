# 04_encapsulation.py
# Topic: OOP - Encapsulation
# What it does: A BankAccount class keeps its balance private (name mangling
# with __balance) and only allows access through getters and setters,
# so invalid values cannot be set directly.

class BankAccount:
    """Balance is private; use get_balance / deposit / withdraw to change it."""

    def __init__(self, owner, balance):
        self.owner = owner
        self.__balance = balance   # private attribute (double underscore)

    def get_balance(self):
        """Getter: read the balance safely."""
        return self.__balance

    def set_balance(self, new_balance):
        """Setter: reject negative balances."""
        if new_balance < 0:
            print("Error: balance cannot be negative!")
        else:
            self.__balance = new_balance

    def deposit(self, amount):
        if amount <= 0:
            print("Deposit amount must be positive.")
        else:
            self.__balance += amount

    def show(self):
        print(f"Account holder: {self.owner}")
        print(f"Balance: Rs. {self.get_balance()}")


# --- Demo (no input needed) ---
# change this value to try your own input
account = BankAccount("Abhi Yadav", 5000)
account.show()

print("\nDepositing Rs. 1500...")
account.deposit(1500)
account.show()

print("\nTrying to set a negative balance with the setter...")
account.set_balance(-100)   # rejected by the setter
account.show()

print("\nTrying to read the private attribute directly...")
try:
    print(account.__balance)
except AttributeError as e:
    print(f"Blocked! Python says: {e}")

# Sample run (python3 04_encapsulation.py):
# Account holder: Abhi Yadav
# Balance: Rs. 5000
#
# Depositing Rs. 1500...
# Account holder: Abhi Yadav
# Balance: Rs. 6500
#
# Trying to set a negative balance with the setter...
# Error: balance cannot be negative!
# Account holder: Abhi Yadav
# Balance: Rs. 6500
#
# Trying to read the private attribute directly...
# Blocked! Python says: 'BankAccount' object has no attribute '__balance'
