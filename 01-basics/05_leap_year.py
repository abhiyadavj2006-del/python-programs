# 05_leap_year.py
# Topic: Basics - if-else with logical operators
# This program checks whether a year is a leap year.
# A year is a leap year if it is divisible by 400,
# OR divisible by 4 but not by 100.

year = 2024  # change this value to try your own input

if (year % 400 == 0) or (year % 4 == 0 and year % 100 != 0):
    print(year, "is a leap year.")
else:
    print(year, "is not a leap year.")

# Sample run:
#   $ python3 05_leap_year.py
#   Output:
#   2024 is a leap year.
