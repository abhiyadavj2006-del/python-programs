# 03_prime_check.py
# Topic: Loops - for loop with a flag variable
# This program checks whether a number is prime.
# A prime number is only divisible by 1 and itself.

num = 29  # change this value to try your own input

if num <= 1:
    print(num, "is not a prime number.")
else:
    is_prime = True
    # A factor larger than num // 2 cannot divide num (except num itself),
    # so we only need to check up to num // 2.
    for i in range(2, num // 2 + 1):
        if num % i == 0:
            is_prime = False
            break

    if is_prime:
        print(num, "is a prime number.")
    else:
        print(num, "is not a prime number.")

# Sample run:
#   $ python3 03_prime_check.py
#   Output:
#   29 is a prime number.
