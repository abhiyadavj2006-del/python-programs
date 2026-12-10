# 06_merge_sort.py
# Topic: DSA - Merge Sort (divide and conquer)
# This program sorts a list with merge sort: split it in half,
# sort each half, then merge the two sorted halves.

def merge_sort(arr):
    """Return a new sorted list, using merge sort."""
    if len(arr) <= 1:
        return arr
    mid = len(arr) // 2
    left = merge_sort(arr[:mid])
    right = merge_sort(arr[mid:])
    return merge(left, right)


def merge(left, right):
    """Merge two sorted lists into one sorted list."""
    merged = []
    i = j = 0
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            merged.append(left[i])
            i += 1
        else:
            merged.append(right[j])
            j += 1
    merged += left[i:]
    merged += right[j:]
    return merged


numbers = [38, 27, 43, 3, 9, 82, 10]  # change these values to try your own input

print("Original:", numbers)
print("Sorted:  ", merge_sort(numbers))

# Sample run:
#   $ python3 06_merge_sort.py
#   Output:
#   Original: [38, 27, 43, 3, 9, 82, 10]
#   Sorted:   [3, 9, 10, 27, 38, 43, 82]
