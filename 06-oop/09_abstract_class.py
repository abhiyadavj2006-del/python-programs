# 09_abstract_class.py
# Topic: OOP - abstract base classes with the abc module
# This program defines an abstract Shape: every shape must
# provide its own area() method, and Shape itself cannot be used.

from abc import ABC, abstractmethod
import math


class Shape(ABC):
    """A shape must know how to compute its own area."""

    @abstractmethod
    def area(self):
        pass


class Circle(Shape):
    def __init__(self, radius):
        self.radius = radius

    def area(self):
        return math.pi * self.radius ** 2


class Rectangle(Shape):
    def __init__(self, length, width):
        self.length = length
        self.width = width

    def area(self):
        return self.length * self.width


for shape in (Circle(5), Rectangle(4, 6)):
    print(type(shape).__name__, "area:", round(shape.area(), 2))

# Sample run:
#   $ python3 09_abstract_class.py
#   Output:
#   Circle area: 78.54
#   Rectangle area: 24
