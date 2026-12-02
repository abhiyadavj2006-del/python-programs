# 02_multiplication_table.py
# Topic: Loops - for loop
# This program prints the multiplication table of a number (up to 10).

num = 7  # change this value to try your own input

print("Multiplication table of", num, ":")
for i in range(1, 11):
    print(num, "x", i, "=", num * i)

# Sample run:
#   $ python3 02_multiplication_table.py
#   Output:
#   Multiplication table of 7 :
#   7 x 1 = 7
#   7 x 2 = 14
#   7 x 3 = 21
#   7 x 4 = 28
#   7 x 5 = 35
#   7 x 6 = 42
#   7 x 7 = 49
#   7 x 8 = 56
#   7 x 9 = 63
#   7 x 10 = 70
