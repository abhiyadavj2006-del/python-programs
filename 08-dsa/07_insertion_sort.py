# 07_insertion_sort.py
# Topic: DSA - Insertion Sort
# This program sorts a list with insertion sort: take each
# element in turn and insert it into its correct place in the
# already-sorted part on the left.

def insertion_sort(arr):
    """Sort the list in place with insertion sort."""
    for i in range(1, len(arr)):
        key = arr[i]
        j = i - 1
        while j >= 0 and arr[j] > key:
            arr[j + 1] = arr[j]
            j -= 1
        arr[j + 1] = key
    return arr


numbers = [5, 2, 9, 1, 7]  # change these values to try your own input

print("Original:", numbers)
print("Sorted:  ", insertion_sort(numbers.copy()))

# Sample run:
#   $ python3 07_insertion_sort.py
#   Output:
#   Original: [5, 2, 9, 1, 7]
#   Sorted:   [1, 2, 5, 7, 9]
