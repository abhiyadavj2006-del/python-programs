# 14_partial_functions.py
# Topic: Functions - functools.partial
# This program shows partial functions: fixing some arguments
# of a function to make a simpler new function.

from functools import partial


def multiply(x, y):
    return x * y


def power(base, exponent):
    return base ** exponent


double = partial(multiply, 2)   # double(x) = multiply(2, x)
triple = partial(multiply, 3)   # triple(x) = multiply(3, x)
square = partial(power, exponent=2)  # square(x) = x ** 2

print("double(7) =", double(7))
print("triple(7) =", triple(7))
print("square(9) =", square(9))

# Sample run:
#   $ python3 14_partial_functions.py
#   Output:
#   double(7) = 14
#   triple(7) = 21
#   square(9) = 81
