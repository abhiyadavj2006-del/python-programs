# 04_bubble_sort.py
# Topic: DSA - Bubble Sort
# What it does: Sorts a list by repeatedly comparing neighbours and
# swapping them if they are in the wrong order. Largest values "bubble"
# to the end. Time complexity: O(n^2).

def bubble_sort(arr):
    """Sort the list in place and return it."""
    n = len(arr)
    for i in range(n):
        swapped = False   # optimisation: stop early if already sorted
        for j in range(0, n - i - 1):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]   # swap
                swapped = True
        if not swapped:
            break
    return arr


# --- Demo (no input needed) ---
# change this value to try your own input
numbers = [64, 34, 25, 12, 22, 11, 90]
print(f"Original list: {numbers}")

sorted_numbers = bubble_sort(numbers)
print(f"Sorted list  : {sorted_numbers}")

# Sample run (python3 04_bubble_sort.py):
# Original list: [64, 34, 25, 12, 22, 11, 90]
# Sorted list  : [11, 12, 22, 25, 34, 64, 90]
