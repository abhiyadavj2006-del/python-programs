# 04_fibonacci_series.py
# Topic: Loops - for loop with two variables
# This program prints the first n Fibonacci numbers.
# Each number is the sum of the two numbers before it:
# 0, 1, 1, 2, 3, 5, 8, 13, ...

n = 10  # change this value to try your own input

a = 0
b = 1

print("Fibonacci series (first", n, "numbers):")
for i in range(n):
    print(a, end=" ")
    a, b = b, a + b  # move one step forward in the series
print()  # newline at the end

# Sample run:
#   $ python3 04_fibonacci_series.py
#   Output:
#   Fibonacci series (first 10 numbers):
#   0 1 1 2 3 5 8 13 21 34
