# 10_floyds_triangle.py
# Topic: Loops and Patterns - nested loops with a counter
# This program prints Floyd's triangle: consecutive numbers
# arranged in a right-angled triangle.

rows = 5  # change this value to try your own input

number = 1
for i in range(1, rows + 1):
    for j in range(i):
        print(number, end=" ")
        number += 1
    print()

# Sample run:
#   $ python3 10_floyds_triangle.py
#   Output:
#   1
#   2 3
#   4 5 6
#   7 8 9 10
#   11 12 13 14 15
