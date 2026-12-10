# 01_map_filter_reduce.py
# Topic: Advanced Functions - map, filter and reduce
# This program shows the three classic functional tools:
# map() transforms every element, filter() keeps some, and
# reduce() combines them all into one value.

from functools import reduce

numbers = [1, 2, 3, 4, 5]  # change these values to try your own input

squares = list(map(lambda x: x * x, numbers))
evens = list(filter(lambda x: x % 2 == 0, numbers))
total = reduce(lambda a, b: a + b, numbers)
product = reduce(lambda a, b: a * b, numbers)

print("Numbers:", numbers)
print("Squares (map):", squares)
print("Evens (filter):", evens)
print("Sum (reduce):", total)
print("Product (reduce):", product)

# Sample run:
#   $ python3 01_map_filter_reduce.py
#   Output:
#   Numbers: [1, 2, 3, 4, 5]
#   Squares (map): [1, 4, 9, 16, 25]
#   Evens (filter): [2, 4]
#   Sum (reduce): 15
#   Product (reduce): 120
