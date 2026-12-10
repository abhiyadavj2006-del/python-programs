# 01_set_union_intersection_diff.py
# Topic: Sets and Tuples - set operations
# This program shows union, intersection, difference and
# symmetric difference between two sets.

a = {1, 2, 3, 4}  # change these values to try your own input
b = {3, 4, 5, 6}  # change these values to try your own input

print("Set A:", a)
print("Set B:", b)
print("Union (A | B):", a | b)
print("Intersection (A & B):", a & b)
print("Difference (A - B):", a - b)
print("Symmetric difference (A ^ B):", a ^ b)

# Sample run:
#   $ python3 01_set_union_intersection_diff.py
#   Output:
#   Set A: {1, 2, 3, 4}
#   Set B: {3, 4, 5, 6}
#   Union (A | B): {1, 2, 3, 4, 5, 6}
#   Intersection (A & B): {3, 4}
#   Difference (A - B): {1, 2}
#   Symmetric difference (A ^ B): {1, 2, 5, 6}
