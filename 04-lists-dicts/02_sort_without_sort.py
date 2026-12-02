# Sort Without sort() — Lists (Bubble Sort)
# Sorts a list in ascending order using bubble sort.

# change this value to try your own input
numbers = [64, 25, 12, 22, 11, 90]
original = numbers.copy()

n = len(numbers)
# bubble sort: after each pass, the largest unsorted element
# "bubbles up" to its correct position at the end
for i in range(n):
    for j in range(0, n - i - 1):
        if numbers[j] > numbers[j + 1]:
            numbers[j], numbers[j + 1] = numbers[j + 1], numbers[j]

print("Original list:", original)
print("Sorted list  :", numbers)

# Sample run:
# $ python3 02_sort_without_sort.py
# Original list: [64, 25, 12, 22, 11, 90]
# Sorted list  : [11, 12, 22, 25, 64, 90]
