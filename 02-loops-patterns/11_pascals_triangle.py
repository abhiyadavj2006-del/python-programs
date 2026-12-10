# 11_pascals_triangle.py
# Topic: Loops and Patterns - building rows from the previous row
# This program prints Pascal's triangle. Each number is the sum of
# the two numbers directly above it.

rows = 5  # change this value to try your own input

triangle = [[1]]
for i in range(1, rows):
    previous = triangle[-1]
    row = [1]
    for j in range(1, len(previous)):
        row.append(previous[j - 1] + previous[j])
    row.append(1)
    triangle.append(row)

for i, row in enumerate(triangle):
    print(" " * (rows - i - 1), end="")
    print(" ".join(str(n) for n in row))

# Sample run:
#   $ python3 11_pascals_triangle.py
#   Output:
#       1
#      1 1
#     1 2 1
#    1 3 3 1
#   1 4 6 4 1
