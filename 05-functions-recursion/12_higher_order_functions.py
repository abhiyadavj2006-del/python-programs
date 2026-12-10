# 12_higher_order_functions.py
# Topic: Functions - functions as arguments and return values
# This program shows higher-order functions: a function that
# takes another function as an argument, and one that returns one.

def double(x):
    return x * 2


def apply_twice(func, value):
    """Apply func to value twice: func(func(value))."""
    return func(func(value))


def make_adder(n):
    """Return a function that adds n to its argument."""
    def adder(x):
        return x + n
    return adder


print("apply_twice(double, 5) =", apply_twice(double, 5))

add_10 = make_adder(10)
print("add_10(7) =", add_10(7))

numbers = [5, 2, 8, 1]
print("Sorted by last digit:", sorted(numbers, key=lambda x: x % 10))

# Sample run:
#   $ python3 12_higher_order_functions.py
#   Output:
#   apply_twice(double, 5) = 20
#   add_10(7) = 17
#   Sorted by last digit: [1, 2, 5, 8]
