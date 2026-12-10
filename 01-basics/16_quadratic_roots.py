# 16_quadratic_roots.py
# Topic: Basics - solving a quadratic equation
# This program finds the roots of ax^2 + bx + c = 0.
# Roots = (-b +/- sqrt(b^2 - 4ac)) / 2a  (uses cmath for complex roots)

import cmath
import math

a = 1   # change this value to try your own input
b = -3  # change this value to try your own input
c = 2   # change this value to try your own input

discriminant = b * b - 4 * a * c
print("Equation:", a, "x^2 + (", b, ")x +", c, "= 0")
print("Discriminant:", discriminant)

if discriminant >= 0:
    root1 = (-b + math.sqrt(discriminant)) / (2 * a)
    root2 = (-b - math.sqrt(discriminant)) / (2 * a)
else:
    root1 = (-b + cmath.sqrt(discriminant)) / (2 * a)
    root2 = (-b - cmath.sqrt(discriminant)) / (2 * a)

print("Root 1:", root1)
print("Root 2:", root2)

# Sample run:
#   $ python3 16_quadratic_roots.py
#   Output:
#   Equation: 1 x^2 + ( -3 )x + 2 = 0
#   Discriminant: 1
#   Root 1: 2.0
#   Root 2: 1.0
