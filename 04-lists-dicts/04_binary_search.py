# Binary Search — Lists
# Searches a SORTED list by repeatedly halving the search range.
# Much faster than linear search on large lists.

# change these values to try your own input
numbers = [5, 12, 23, 34, 45, 56, 67, 78, 89]
target = 56

low = 0
high = len(numbers) - 1
found_index = -1

while low <= high:
    mid = (low + high) // 2
    if numbers[mid] == target:
        found_index = mid
        break
    elif numbers[mid] < target:
        low = mid + 1   # target is in the right half
    else:
        high = mid - 1  # target is in the left half

print("List  :", numbers)
print("Target:", target)
if found_index != -1:
    print(f"Found at index {found_index}")
else:
    print("Not found in the list")

# Sample run:
# $ python3 04_binary_search.py
# List  : [5, 12, 23, 34, 45, 56, 67, 78, 89]
# Target: 56
# Found at index 5
