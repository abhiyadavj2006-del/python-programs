# 02_tuple_unpacking.py
# Topic: Sets and Tuples - unpacking and starred expressions
# This program shows tuple unpacking: splitting a tuple into
# named variables, and grabbing the rest with *.

point = (3, 4)  # change these values to try your own input
x, y = point
print("Point:", point, "-> x =", x, ", y =", y)

numbers = (1, 2, 3, 4, 5)
first, second, *rest = numbers
print("First:", first, "| Second:", second, "| Rest:", rest)

head, *middle, tail = numbers
print("Head:", head, "| Middle:", middle, "| Tail:", tail)

# Sample run:
#   $ python3 02_tuple_unpacking.py
#   Output:
#   Point: (3, 4) -> x = 3 , y = 4
#   First: 1 | Second: 2 | Rest: [3, 4, 5]
#   Head: 1 | Middle: [2, 3, 4] | Tail: 5
