# 13_dataclass_example.py
# Topic: OOP - dataclasses (less boilerplate for data classes)
# This program shows @dataclass: Python writes __init__,
# __repr__ and __eq__ for you, so the class stays tiny.

from dataclasses import dataclass


@dataclass
class Student:
    """A student record: name, roll number and marks."""
    name: str
    roll: int
    marks: int


s1 = Student("Asha", 101, 88)  # change these values to try your own input
s2 = Student("Asha", 101, 88)
s3 = Student("Rahul", 102, 75)

print(s1)  # __repr__ comes free with @dataclass
print("s1 == s2:", s1 == s2)
print("s1 == s3:", s1 == s3)
print("Name:", s1.name, "| Roll:", s1.roll, "| Marks:", s1.marks)

# Sample run:
#   $ python3 13_dataclass_example.py
#   Output:
#   Student(name='Asha', roll=101, marks=88)
#   s1 == s2: True
#   s1 == s3: False
#   Name: Asha | Roll: 101 | Marks: 88
