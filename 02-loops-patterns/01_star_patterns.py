# 01_star_patterns.py
# Topic: Loops and patterns - nested loops
# This program prints three star patterns:
# (1) right-angled triangle, (2) pyramid, (3) diamond.

n = 5  # change this value to change the size of the patterns

# --- Pattern 1: Right-angled triangle ---
print("Right-angled triangle:")
for i in range(1, n + 1):
    print("* " * i)

# --- Pattern 2: Pyramid ---
print("\nPyramid:")
for i in range(1, n + 1):
    spaces = " " * (n - i)
    stars = "* " * i
    print(spaces + stars)

# --- Pattern 3: Diamond ---
print("\nDiamond:")
for i in range(1, n + 1):  # top half (including middle row)
    spaces = " " * (n - i)
    stars = "* " * i
    print(spaces + stars)
for i in range(n - 1, 0, -1):  # bottom half
    spaces = " " * (n - i)
    stars = "* " * i
    print(spaces + stars)

# Sample run:
#   $ python3 01_star_patterns.py
#   Output:
#   Right-angled triangle:
#   *
#   * *
#   * * *
#   * * * *
#   * * * * *
#   
#   Pyramid:
#       *
#      * *
#     * * *
#    * * * *
#   * * * * *
#   
#   Diamond:
#       *
#      * *
#     * * *
#    * * * *
#   * * * * *
#    * * * *
#     * * *
#      * *
#       *
