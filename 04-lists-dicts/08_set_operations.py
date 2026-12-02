# Set Operations — Sets and List Comprehensions
# Union, intersection, difference and symmetric difference,
# plus a few list comprehension examples.

# change these values to try your own input
set_a = {1, 2, 3, 4, 5}
set_b = {4, 5, 6, 7, 8}

print("Set A:", set_a)
print("Set B:", set_b)
print("Union               :", set_a | set_b)
print("Intersection        :", set_a & set_b)
print("Difference (A - B)  :", set_a - set_b)
print("Symmetric difference:", set_a ^ set_b)

# --- bonus: list comprehensions ---
numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
squares = [n * n for n in numbers]
evens = [n for n in numbers if n % 2 == 0]
doubled_odds = [n * 2 for n in numbers if n % 2 != 0]

print("\nNumbers      :", numbers)
print("Squares      :", squares)
print("Even numbers :", evens)
print("Doubled odds :", doubled_odds)

# Sample run:
# $ python3 08_set_operations.py
# Set A: {1, 2, 3, 4, 5}
# Set B: {4, 5, 6, 7, 8}
# Union               : {1, 2, 3, 4, 5, 6, 7, 8}
# Intersection        : {4, 5}
# Difference (A - B)  : {1, 2, 3}
# Symmetric difference: {1, 2, 3, 6, 7, 8}
#
# Numbers      : [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
# Squares      : [1, 4, 9, 16, 25, 36, 49, 64, 81, 100]
# Even numbers : [2, 4, 6, 8, 10]
# Doubled odds : [2, 6, 10, 14, 18]
