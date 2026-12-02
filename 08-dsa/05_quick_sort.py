# 05_quick_sort.py
# Topic: DSA - Quick Sort (recursive)
# What it does: Picks a pivot (here the middle element), splits the list
# into elements smaller / equal / greater than the pivot, and sorts each
# part recursively. Average time complexity: O(n log n).

def quick_sort(arr):
    """Return a new sorted list (does not change the original)."""
    if len(arr) <= 1:
        return arr   # base case: empty or single-element list is sorted

    pivot = arr[len(arr) // 2]   # middle element as pivot
    left = [x for x in arr if x < pivot]    # smaller than pivot
    middle = [x for x in arr if x == pivot]  # equal to pivot
    right = [x for x in arr if x > pivot]   # greater than pivot

    return quick_sort(left) + middle + quick_sort(right)


# --- Demo (no input needed) ---
# change this value to try your own input
numbers = [33, 10, 55, 71, 29, 3, 42]
print(f"Original list: {numbers}")

sorted_numbers = quick_sort(numbers)
print(f"Sorted list  : {sorted_numbers}")
print(f"Original list unchanged: {numbers}")

# Sample run (python3 05_quick_sort.py):
# Original list: [33, 10, 55, 71, 29, 3, 42]
# Sorted list  : [3, 10, 29, 33, 42, 55, 71]
# Original list unchanged: [33, 10, 55, 71, 29, 3, 42]
