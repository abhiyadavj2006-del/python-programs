# 05_common_elements.py
# Topic: Sets and Tuples - common elements via set intersection
# This program finds the elements that two lists share, using
# sets, and returns them in sorted order.

list1 = [1, 2, 3, 4, 5]  # change these values to try your own input
list2 = [4, 5, 6, 7]     # change these values to try your own input

common = sorted(set(list1) & set(list2))
only_in_first = sorted(set(list1) - set(list2))
only_in_second = sorted(set(list2) - set(list1))

print("List 1:", list1)
print("List 2:", list2)
print("Common elements:", common)
print("Only in list 1:", only_in_first)
print("Only in list 2:", only_in_second)

# Sample run:
#   $ python3 05_common_elements.py
#   Output:
#   List 1: [1, 2, 3, 4, 5]
#   List 2: [4, 5, 6, 7]
#   Common elements: [4, 5]
#   Only in list 1: [1, 2, 3]
#   Only in list 2: [6, 7]
