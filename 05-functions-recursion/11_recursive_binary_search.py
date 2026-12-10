# 11_recursive_binary_search.py
# Topic: Recursion - binary search
# This program searches a sorted list by recursion: check the
# middle element, then search only the half that can hold the target.

def binary_search(arr, target, low, high):
    """Return the index of target in arr[low:high+1], or -1."""
    if low > high:
        return -1
    mid = (low + high) // 2
    if arr[mid] == target:
        return mid
    if target < arr[mid]:
        return binary_search(arr, target, low, mid - 1)
    return binary_search(arr, target, mid + 1, high)


arr = [2, 5, 8, 12, 16, 23, 38, 56, 72, 91]  # change these values to try your own input

for target in (23, 100):
    index = binary_search(arr, target, 0, len(arr) - 1)
    if index != -1:
        print(target, "found at index", index)
    else:
        print(target, "not found in the list")

# Sample run:
#   $ python3 11_recursive_binary_search.py
#   Output:
#   23 found at index 5
#   100 not found in the list
