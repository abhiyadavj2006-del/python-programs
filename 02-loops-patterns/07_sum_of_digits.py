# 07_sum_of_digits.py
# Topic: Loops - while loop, extracting digits
# This program finds the sum of the digits of a number.
# Example: 12345 -> 1 + 2 + 3 + 4 + 5 = 15

num = 12345  # change this value to try your own input

total = 0
temp = num

while temp > 0:
    digit = temp % 10   # take the last digit
    total = total + digit
    temp = temp // 10   # drop the last digit

print("Sum of digits of", num, "is", total)

# Sample run:
#   $ python3 07_sum_of_digits.py
#   Output:
#   Sum of digits of 12345 is 15
