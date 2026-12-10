# 07_operator_overloading.py
# Topic: OOP - operator overloading with dunder methods
# This program shows how to make your own class work with the
# + operator by defining __add__ (and __str__ for printing).

class Vector:
    """A 2D vector with x and y components."""

    def __init__(self, x, y):
        self.x = x
        self.y = y

    def __add__(self, other):
        """Add two vectors component by component."""
        return Vector(self.x + other.x, self.y + other.y)

    def __str__(self):
        return f"Vector({self.x}, {self.y})"


v1 = Vector(2, 3)  # change these values to try your own input
v2 = Vector(4, 5)  # change these values to try your own input

print("v1 =", v1)
print("v2 =", v2)
print("v1 + v2 =", v1 + v2)

# Sample run:
#   $ python3 07_operator_overloading.py
#   Output:
#   v1 = Vector(2, 3)
#   v2 = Vector(4, 5)
#   v1 + v2 = Vector(6, 8)
