# 02_age_calculator.py
# Topic: Date and Time - age from a birth date
# This program calculates a person's age in years from their
# date of birth, against a fixed reference date.

from datetime import date

birth = date(2006, 5, 15)      # change this value to try your own input
today = date(2026, 12, 10)     # change this value to try your own input

age = today.year - birth.year
# Subtract one if the birthday has not happened yet this year.
if (today.month, today.day) < (birth.month, birth.day):
    age -= 1

print("Date of birth:", birth)
print("Reference date:", today)
print("Age:", age, "years")

# Sample run:
#   $ python3 02_age_calculator.py
#   Output:
#   Date of birth: 2006-05-15
#   Reference date: 2026-12-10
#   Age: 20 years
