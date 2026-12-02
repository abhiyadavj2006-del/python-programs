# 06_armstrong_number.py
# Topic: Loops - while loop, powers of digits
# This program checks whether a number is an Armstrong number.
# An Armstrong number equals the sum of its own digits each
# raised to the power of the number of digits.
# Example: 153 = 1^3 + 5^3 + 3^3 = 1 + 125 + 27 = 153

num = 153  # change this value to try your own input

original = num
num_digits = len(str(num))  # how many digits the number has

total = 0
temp = num
while temp > 0:
    digit = temp % 10
    total = total + digit ** num_digits
    temp = temp // 10

if total == original:
    print(original, "is an Armstrong number.")
else:
    print(original, "is not an Armstrong number.")

# Sample run:
#   $ python3 06_armstrong_number.py
#   Output:
#   153 is an Armstrong number.
