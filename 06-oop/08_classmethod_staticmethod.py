# 08_classmethod_staticmethod.py
# Topic: OOP - @classmethod and @staticmethod
# This program shows the difference: a classmethod builds an
# object from a string, a staticmethod is a plain helper that
# needs neither the object nor the class.

from datetime import date


class Employee:
    """An employee with a name and a salary."""

    def __init__(self, name, salary):
        self.name = name
        self.salary = salary

    @classmethod
    def from_string(cls, text):
        """Build an Employee from "Name-Salary"."""
        name, salary = text.split("-")
        return cls(name, int(salary))

    @staticmethod
    def is_workday(day):
        """Return True if the given date is Mon-Fri."""
        return day.weekday() < 5

    def __str__(self):
        return f"Employee({self.name}, Rs {self.salary})"


emp = Employee.from_string("Asha-50000")  # change this value to try your own input
print(emp)
print("2026-12-10 is a workday:", Employee.is_workday(date(2026, 12, 10)))
print("2026-12-13 is a workday:", Employee.is_workday(date(2026, 12, 13)))

# Sample run:
#   $ python3 08_classmethod_staticmethod.py
#   Output:
#   Employee(Asha, Rs 50000)
#   2026-12-10 is a workday: True
#   2026-12-13 is a workday: False
