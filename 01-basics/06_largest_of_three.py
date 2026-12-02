# 06_largest_of_three.py
# Topic: Basics - if-elif-else comparisons
# This program finds the largest of three numbers.

a = 10  # change this value to try your own input
b = 25  # change this value to try your own input
c = 15  # change this value to try your own input

if a >= b and a >= c:
    largest = a
elif b >= a and b >= c:
    largest = b
else:
    largest = c

print("The numbers are:", a, b, "and", c)
print("The largest number is:", largest)

# Sample run:
#   $ python3 06_largest_of_three.py
#   Output:
#   The numbers are: 10 25 and 15
#   The largest number is: 25
