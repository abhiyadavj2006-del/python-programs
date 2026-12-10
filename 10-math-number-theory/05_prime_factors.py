# 05_prime_factors.py
# Topic: Math and Number Theory - prime factorization
# This program breaks a number into its prime factors by trial
# division: divide by 2, then 3, then 5, and so on.

def prime_factors(n):
    """Return the list of prime factors of n (with repeats)."""
    factors = []
    divisor = 2
    while divisor * divisor <= n:
        while n % divisor == 0:
            factors.append(divisor)
            n //= divisor
        divisor += 1
    if n > 1:
        factors.append(n)
    return factors


for n in (84, 97):  # change these values to try your own input
    print("Prime factors of", n, ":", prime_factors(n))

# Sample run:
#   $ python3 05_prime_factors.py
#   Output:
#   Prime factors of 84 : [2, 2, 3, 7]
#   Prime factors of 97 : [97]
