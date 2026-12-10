# 11_list_rotate.py
# Topic: Lists - slicing
# This program rotates a list: left rotation moves the first
# k elements to the end, right rotation moves the last k to the front.

numbers = [1, 2, 3, 4, 5]  # change these values to try your own input
k = 2  # change this value to try your own input

left = numbers[k:] + numbers[:k]
right = numbers[-k:] + numbers[:-k]

print("Original list:", numbers)
print("Rotate left by", k, ":", left)
print("Rotate right by", k, ":", right)

# Sample run:
#   $ python3 11_list_rotate.py
#   Output:
#   Original list: [1, 2, 3, 4, 5]
#   Rotate left by 2 : [3, 4, 5, 1, 2]
#   Rotate right by 2 : [4, 5, 1, 2, 3]
