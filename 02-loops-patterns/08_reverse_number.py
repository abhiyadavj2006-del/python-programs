# 08_reverse_number.py
# Topic: Loops - while loop, reversing digits
# This program reverses the digits of a number.
# Example: 12345 -> 54321

num = 12345  # change this value to try your own input

reversed_num = 0
temp = num

while temp > 0:
    digit = temp % 10                  # take the last digit
    reversed_num = reversed_num * 10 + digit
    temp = temp // 10                  # drop the last digit

print("Original number:", num)
print("Reversed number:", reversed_num)

# Sample run:
#   $ python3 08_reverse_number.py
#   Output:
#   Original number: 12345
#   Reversed number: 54321
