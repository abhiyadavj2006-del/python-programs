# 06_lcm_of_list.py
# Topic: Math and Number Theory - LCM of many numbers
# This program finds the least common multiple of a whole list,
# using math.gcd: lcm(a, b) = a * b // gcd(a, b).

import math


def lcm(a, b):
    """Least common multiple of two numbers."""
    return a * b // math.gcd(a, b)


def lcm_of_list(numbers):
    """Least common multiple of a list of numbers."""
    result = numbers[0]
    for n in numbers[1:]:
        result = lcm(result, n)
    return result


print("LCM of [4, 6, 8]:", lcm_of_list([4, 6, 8]))  # change these values to try your own input
print("LCM of [3, 5, 7]:", lcm_of_list([3, 5, 7]))

# Sample run:
#   $ python3 06_lcm_of_list.py
#   Output:
#   LCM of [4, 6, 8]: 24
#   LCM of [3, 5, 7]: 105
