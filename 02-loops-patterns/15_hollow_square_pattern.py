# 15_hollow_square_pattern.py
# Topic: Loops and Patterns - printing only the border
# This program prints a hollow square: stars on the border,
# spaces inside.

size = 5  # change this value to try your own input

for i in range(size):
    for j in range(size):
        if i == 0 or i == size - 1 or j == 0 or j == size - 1:
            print("*", end=" ")
        else:
            print(" ", end=" ")
    print()

# Sample run:
#   $ python3 15_hollow_square_pattern.py
#   Output:
#   * * * * *
#   *       *
#   *       *
#   *       *
#   * * * * *
