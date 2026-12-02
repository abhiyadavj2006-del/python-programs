# 05_palindrome_number.py
# Topic: Loops - while loop, reversing digits
# This program checks whether a number reads the same forwards
# and backwards (e.g. 121, 1331). It reverses the number and
# compares the reversed number with the original.

num = 121  # change this value to try your own input

original = num
reversed_num = 0

while num > 0:
    digit = num % 10          # take the last digit
    reversed_num = reversed_num * 10 + digit
    num = num // 10           # drop the last digit

if original == reversed_num:
    print(original, "is a palindrome number.")
else:
    print(original, "is not a palindrome number.")

# Sample run:
#   $ python3 05_palindrome_number.py
#   Output:
#   121 is a palindrome number.
