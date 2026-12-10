# 09_number_pyramid.py
# Topic: Loops and Patterns - nested loops
# This program prints a pyramid where each row counts 1, 2, 3, ...

rows = 5  # change this value to try your own input

for i in range(1, rows + 1):
    print(" " * (rows - i), end="")
    for j in range(1, i + 1):
        print(j, end=" ")
    print()

# Sample run:
#   $ python3 09_number_pyramid.py
#   Output:
#       1
#      1 2
#     1 2 3
#    1 2 3 4
#   1 2 3 4 5
