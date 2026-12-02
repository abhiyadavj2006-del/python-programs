# 10_factorial.py
# Topic: Basics - for loop
# This program calculates the factorial of a number using a loop.
# Factorial of n = 1 x 2 x 3 x ... x n  (e.g. 5! = 120)

n = 5  # change this value to try your own input

factorial = 1
for i in range(1, n + 1):
    factorial = factorial * i

print("Factorial of", n, "is", factorial)

# Sample run:
#   $ python3 10_factorial.py
#   Output:
#   Factorial of 5 is 120
