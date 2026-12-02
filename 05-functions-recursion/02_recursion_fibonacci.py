# Fibonacci Using Recursion — Functions & Recursion
# Prints the first n Fibonacci numbers using a recursive function.

def fibonacci(n):
    """Return the nth Fibonacci number (0, 1, 1, 2, 3, 5, ...)."""
    if n == 0:  # base cases
        return 0
    if n == 1:
        return 1
    return fibonacci(n - 1) + fibonacci(n - 2)  # recursive case

# change this value to try your own input
terms = 10

series = [fibonacci(i) for i in range(terms)]
print(f"First {terms} Fibonacci numbers:")
print(series)

# Sample run:
# $ python3 02_recursion_fibonacci.py
# First 10 Fibonacci numbers:
# [0, 1, 1, 2, 3, 5, 8, 13, 21, 34]
