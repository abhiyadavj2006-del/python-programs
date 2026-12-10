# 03_happy_number.py
# Topic: Math and Number Theory - happy numbers
# This program checks happy numbers: replace a number by the sum
# of the squares of its digits, again and again. If you reach 1,
# the number is happy; if you loop, it is not.

def is_happy(n):
    """Return True if n is a happy number."""
    seen = set()
    while n != 1 and n not in seen:
        seen.add(n)
        n = sum(int(d) ** 2 for d in str(n))
    return n == 1


for n in (19, 20):  # change these values to try your own input
    print(n, "is happy:", is_happy(n))

print("Happy numbers below 30:", [n for n in range(1, 30) if is_happy(n)])

# Sample run:
#   $ python3 03_happy_number.py
#   Output:
#   19 is happy: True
#   20 is happy: False
#   Happy numbers below 30: [1, 7, 10, 13, 19, 23, 28]
