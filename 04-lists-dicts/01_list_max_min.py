# Largest and Smallest in a List — Lists
# Finds the max and min without using max() or min().

# change this value to try your own input
numbers = [23, 5, 89, 12, 45, 3, 67]

largest = numbers[0]
smallest = numbers[0]

for num in numbers:
    if num > largest:
        largest = num
    if num < smallest:
        smallest = num

print("List    :", numbers)
print("Largest :", largest)
print("Smallest:", smallest)

# Sample run:
# $ python3 01_list_max_min.py
# List    : [23, 5, 89, 12, 45, 3, 67]
# Largest : 89
# Smallest: 3
