# 12_merge_sorted_lists.py
# Topic: Lists - the merge step of merge sort
# This program merges two already-sorted lists into one sorted
# list, comparing the front elements one pair at a time.

list1 = [1, 3, 5, 7]  # change these values to try your own input
list2 = [2, 4, 6, 8]  # change these values to try your own input

merged = []
i = j = 0
while i < len(list1) and j < len(list2):
    if list1[i] <= list2[j]:
        merged.append(list1[i])
        i += 1
    else:
        merged.append(list2[j])
        j += 1
merged += list1[i:]
merged += list2[j:]

print("List 1:", list1)
print("List 2:", list2)
print("Merged:", merged)

# Sample run:
#   $ python3 12_merge_sorted_lists.py
#   Output:
#   List 1: [1, 3, 5, 7]
#   List 2: [2, 4, 6, 8]
#   Merged: [1, 2, 3, 4, 5, 6, 7, 8]
