# 08_selection_sort.py
# Topic: DSA - Selection Sort
# This program sorts a list with selection sort: repeatedly find
# the smallest element in the unsorted part and swap it into place.

def selection_sort(arr):
    """Sort the list in place with selection sort."""
    for i in range(len(arr)):
        smallest = i
        for j in range(i + 1, len(arr)):
            if arr[j] < arr[smallest]:
                smallest = j
        arr[i], arr[smallest] = arr[smallest], arr[i]
    return arr


numbers = [64, 25, 12, 22, 11]  # change these values to try your own input

print("Original:", numbers)
print("Sorted:  ", selection_sort(numbers.copy()))

# Sample run:
#   $ python3 08_selection_sort.py
#   Output:
#   Original: [64, 25, 12, 22, 11]
#   Sorted:   [11, 12, 22, 25, 64]
