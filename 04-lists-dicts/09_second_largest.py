# 09_second_largest.py
# Topic: Lists - finding the second largest without sort()
# This program finds the largest and second largest numbers in
# a list in a single pass.

numbers = [10, 5, 8, 20, 15]  # change these values to try your own input

largest = second = None
for n in numbers:
    if largest is None or n > largest:
        second = largest
        largest = n
    elif n != largest and (second is None or n > second):
        second = n

print("List:", numbers)
print("Largest:", largest)
print("Second largest:", second)

# Sample run:
#   $ python3 09_second_largest.py
#   Output:
#   List: [10, 5, 8, 20, 15]
#   Largest: 20
#   Second largest: 15
