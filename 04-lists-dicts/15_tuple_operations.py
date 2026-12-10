# 15_tuple_operations.py
# Topic: Tuples - packing, unpacking and built-in functions
# This program shows the basic operations on a tuple: length,
# count, index, min, max, sum, unpacking and swapping.

t = (10, 20, 30, 20, 40)  # change these values to try your own input

print("Tuple:", t)
print("Length:", len(t))
print("Count of 20:", t.count(20))
print("Index of 30:", t.index(30))
print("Minimum:", min(t), "| Maximum:", max(t), "| Sum:", sum(t))

a, b, c = (1, 2, 3)
print("Unpacked (1, 2, 3) into:", a, b, c)

x, y = 5, 9
x, y = y, x
print("After swapping 5 and 9:", x, y)

# Sample run:
#   $ python3 15_tuple_operations.py
#   Output:
#   Tuple: (10, 20, 30, 20, 40)
#   Length: 5
#   Count of 20: 2
#   Index of 30: 2
#   Minimum: 10 | Maximum: 40 | Sum: 120
#   Unpacked (1, 2, 3) into: 1 2 3
#   After swapping 5 and 9: 9 5
