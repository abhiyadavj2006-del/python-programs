# Lambda with map() and filter() — Functions
# Short anonymous functions used with map() and filter().

# change this value to try your own input
numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

# map(): apply a function to every element
squares = list(map(lambda x: x * x, numbers))
doubled = list(map(lambda x: x * 2, numbers))

# filter(): keep only elements that pass a test
evens = list(filter(lambda x: x % 2 == 0, numbers))
greater_than_five = list(filter(lambda x: x > 5, numbers))

print("Numbers         :", numbers)
print("Squares (map)   :", squares)
print("Doubled (map)   :", doubled)
print("Evens (filter)  :", evens)
print("Greater than 5  :", greater_than_five)

# Sample run:
# $ python3 05_lambda_map_filter.py
# Numbers         : [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
# Squares (map)   : [1, 4, 9, 16, 25, 36, 49, 64, 81, 100]
# Doubled (map)   : [2, 4, 6, 8, 10, 12, 14, 16, 18, 20]
# Evens (filter)  : [2, 4, 6, 8, 10]
# Greater than 5  : [6, 7, 8, 9, 10]
