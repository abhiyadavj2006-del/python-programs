# 08_generators_intro.py
# Topic: Functions - generators with yield
# This program shows generators: functions that produce values
# one at a time with yield, instead of building a whole list.

def countdown(n):
    """Yield n, n-1, ..., 1, one value at a time."""
    while n > 0:
        yield n
        n -= 1


def squares(n):
    """Yield the squares 1, 4, 9, ... up to n squared."""
    for i in range(1, n + 1):
        yield i * i


print("Countdown from 3:", list(countdown(3)))
print("First 5 squares:", list(squares(5)))

print("Squares one by one:")
for value in squares(3):
    print(" ", value)

# Sample run:
#   $ python3 08_generators_intro.py
#   Output:
#   Countdown from 3: [3, 2, 1]
#   First 5 squares: [1, 4, 9, 16, 25]
#   Squares one by one:
#     1
#     4
#     9
