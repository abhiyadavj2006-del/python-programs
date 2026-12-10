# 02_perfect_number.py
# Topic: Math and Number Theory - perfect numbers
# This program checks perfect numbers: a number is perfect when
# it equals the sum of its proper divisors (28 = 1 + 2 + 4 + 7 + 14).

def is_perfect(n):
    """Return True if n equals the sum of its proper divisors."""
    if n < 2:
        return False
    total = 1
    for i in range(2, int(n ** 0.5) + 1):
        if n % i == 0:
            total += i
            if i != n // i:
                total += n // i
    return total == n


for n in (28, 12):  # change these values to try your own input
    print(n, "is perfect:", is_perfect(n))

perfects = [n for n in range(2, 1000) if is_perfect(n)]
print("Perfect numbers below 1000:", perfects)

# Sample run:
#   $ python3 02_perfect_number.py
#   Output:
#   28 is perfect: True
#   12 is perfect: False
#   Perfect numbers below 1000: [6, 28, 496]
