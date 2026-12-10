# 10_multiple_inheritance.py
# Topic: OOP - multiple inheritance and the MRO
# This program shows a class inheriting from two parents at once,
# and prints the Method Resolution Order (MRO) Python follows.

class Father:
    def skill(self):
        return "driving"


class Mother:
    def skill(self):
        return "cooking"

    def hobby(self):
        return "gardening"


class Child(Father, Mother):
    pass


child = Child()
print("Child's skill (from Father, first in MRO):", child.skill())
print("Child's hobby (from Mother):", child.hobby())
print("MRO:", [c.__name__ for c in Child.__mro__])

# Sample run:
#   $ python3 10_multiple_inheritance.py
#   Output:
#   Child's skill (from Father, first in MRO): driving
#   Child's hobby (from Mother): gardening
#   MRO: ['Child', 'Father', 'Mother', 'object']
