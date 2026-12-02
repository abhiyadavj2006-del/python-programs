# Linear Search — Lists
# Searches for a value by checking each element one by one.

# change these values to try your own input
numbers = [10, 25, 30, 45, 50, 65, 80]
target = 45

found_index = -1
for i in range(len(numbers)):
    if numbers[i] == target:
        found_index = i
        break  # stop as soon as we find it

print("List  :", numbers)
print("Target:", target)
if found_index != -1:
    print(f"Found at index {found_index}")
else:
    print("Not found in the list")

# Sample run:
# $ python3 03_linear_search.py
# List  : [10, 25, 30, 45, 50, 65, 80]
# Target: 45
# Found at index 3
