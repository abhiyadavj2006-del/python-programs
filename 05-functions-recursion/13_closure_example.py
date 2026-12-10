# 13_closure_example.py
# Topic: Functions - closures
# This program shows a closure: a function that remembers the
# variables from the scope where it was created.

def make_multiplier(factor):
    """Return a function that multiplies its input by factor."""
    def multiply(x):
        return x * factor
    return multiply


def make_counter():
    """Return a function that counts 1, 2, 3, ... on each call."""
    count = 0

    def next_count():
        nonlocal count
        count += 1
        return count
    return next_count


times3 = make_multiplier(3)
print("times3(10) =", times3(10))
print("times3(7) =", times3(7))

counter = make_counter()
print("Counter calls:", counter(), counter(), counter())

# Sample run:
#   $ python3 13_closure_example.py
#   Output:
#   times3(10) = 30
#   times3(7) = 21
#   Counter calls: 1 2 3
