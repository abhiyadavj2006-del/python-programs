# 13_count_digits.py
# Topic: Loops - while loop with integer division
# This program counts how many digits a number has, by repeatedly
# dividing it by 10 until nothing is left.

n = 98765  # change this value to try your own input

if n == 0:
    count = 1
else:
    count = 0
    temp = abs(n)
    while temp > 0:
        temp = temp // 10
        count += 1

print("Number:", n)
print("Number of digits:", count)

# Sample run:
#   $ python3 13_count_digits.py
#   Output:
#   Number: 98765
#   Number of digits: 5
