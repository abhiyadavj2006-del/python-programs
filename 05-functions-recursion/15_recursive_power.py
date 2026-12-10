# 15_recursive_power.py
# Topic: Recursion - exponentiation by repeated multiplication
# This program computes base ** exponent using recursion:
# base^0 = 1, and base^n = base * base^(n-1).

def power(base, exponent):
    """Return base ** exponent, computed recursively."""
    if exponent == 0:
        return 1
    return base * power(base, exponent - 1)


print("2^10 =", power(2, 10))
print("3^4 =", power(3, 4))
print("5^0 =", power(5, 0))

# Sample run:
#   $ python3 15_recursive_power.py
#   Output:
#   2^10 = 1024
#   3^4 = 81
#   5^0 = 1
