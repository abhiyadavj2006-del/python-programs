# 09_swap_two_numbers.py
# Topic: Basics - swapping values
# This program swaps two numbers in two ways:
# (1) using a temporary variable, (2) without a temp variable.

# --- Method 1: using a temporary variable ---
a = 5   # change this value to try your own input
b = 10  # change this value to try your own input

print("Before swapping: a =", a, ", b =", b)
temp = a
a = b
b = temp
print("After swapping (with temp variable): a =", a, ", b =", b)

# --- Method 2: without a temp variable (Python tuple unpacking) ---
x = 5   # change this value to try your own input
y = 10  # change this value to try your own input

print("Before swapping: x =", x, ", y =", y)
x, y = y, x  # Python swaps both values in one step
print("After swapping (without temp variable): x =", x, ", y =", y)

# Sample run:
#   $ python3 09_swap_two_numbers.py
#   Output:
#   Before swapping: a = 5 , b = 10
#   After swapping (with temp variable): a = 10 , b = 5
#   Before swapping: x = 5 , y = 10
#   After swapping (without temp variable): x = 10 , y = 5
