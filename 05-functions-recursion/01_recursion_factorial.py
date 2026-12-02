# Factorial Using Recursion — Functions & Recursion
# Computes n! with a recursive function.

def factorial(n):
    """Return n! (n factorial) using recursion."""
    if n == 0 or n == 1:  # base case
        return 1
    return n * factorial(n - 1)  # recursive case

# change this value to try your own input
number = 5

print(f"{number}! = {factorial(number)}")

# Sample run:
# $ python3 01_recursion_factorial.py
# 5! = 120
