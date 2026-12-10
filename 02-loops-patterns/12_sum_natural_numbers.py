# 12_sum_natural_numbers.py
# Topic: Loops - for loop accumulation
# This program finds the sum of the first n natural numbers
# (1 + 2 + ... + n) using a loop, and checks it with the formula
# n * (n + 1) // 2.

n = 100  # change this value to try your own input

total = 0
for i in range(1, n + 1):
    total += i

formula = n * (n + 1) // 2
print("Sum of numbers from 1 to", n, "is", total)
print("Formula check n*(n+1)/2 =", formula)

# Sample run:
#   $ python3 12_sum_natural_numbers.py
#   Output:
#   Sum of numbers from 1 to 100 is 5050
#   Formula check n*(n+1)/2 = 5050
