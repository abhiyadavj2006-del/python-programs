# 10_remove_duplicates_list.py
# Topic: Lists - removing duplicates while keeping order
# This program removes duplicate values from a list without
# changing the order of the first occurrence of each value.

numbers = [1, 2, 2, 3, 4, 4, 5]  # change these values to try your own input

seen = set()
unique = []
for n in numbers:
    if n not in seen:
        seen.add(n)
        unique.append(n)

print("Original list:", numbers)
print("Without duplicates:", unique)

# Sample run:
#   $ python3 10_remove_duplicates_list.py
#   Output:
#   Original list: [1, 2, 2, 3, 4, 4, 5]
#   Without duplicates: [1, 2, 3, 4, 5]
