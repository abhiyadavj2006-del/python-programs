# 05_calendar_month.py
# Topic: Date and Time - the calendar module
# This program prints a month calendar with the calendar module,
# and also checks whether a year is a leap year.

import calendar

year = 2026   # change this value to try your own input
month = 12    # change this value to try your own input

print(calendar.month(year, month))
print("Is", year, "a leap year?", calendar.isleap(year))
print("Is 2024 a leap year?", calendar.isleap(2024))

# Sample run:
#   $ python3 05_calendar_month.py
#   Output:
#      December 2026
#   Mo Tu We Th Fr Sa Su
#       1  2  3  4  5  6
#    7  8  9 10 11 12 13
#   14 15 16 17 18 19 20
#   21 22 23 24 25 26 27
#   28 29 30 31
#
#   Is 2026 a leap year? False
#   Is 2024 a leap year? True
