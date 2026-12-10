# 13_area_perimeter.py
# Topic: Basics - arithmetic with the math module
# This program finds the area and perimeter of a rectangle and a circle.

import math

length = 5  # change this value to try your own input
width = 3   # change this value to try your own input
radius = 4  # change this value to try your own input

rect_area = length * width
rect_perimeter = 2 * (length + width)
circle_area = math.pi * radius ** 2
circumference = 2 * math.pi * radius

print("Rectangle", length, "x", width)
print("  Area:", rect_area)
print("  Perimeter:", rect_perimeter)
print("Circle with radius", radius)
print("  Area:", round(circle_area, 2))
print("  Circumference:", round(circumference, 2))

# Sample run:
#   $ python3 13_area_perimeter.py
#   Output:
#   Rectangle 5 x 3
#     Area: 15
#     Perimeter: 16
#   Circle with radius 4
#     Area: 50.27
#     Circumference: 25.13
