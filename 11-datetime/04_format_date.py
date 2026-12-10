# 04_format_date.py
# Topic: Date and Time - strptime and strftime
# This program parses a date string with strptime, then prints
# it in several formats with strftime.

from datetime import datetime

text = "2026-12-10"  # change this value to try your own input (YYYY-MM-DD)

parsed = datetime.strptime(text, "%Y-%m-%d")
print("Parsed date:", parsed.date())
print("Long form:", parsed.strftime("%A, %d %B %Y"))
print("Short form:", parsed.strftime("%d/%m/%Y"))
print("US form:", parsed.strftime("%B %d, %Y"))
print("ISO form:", parsed.strftime("%Y-%m-%d"))

# Sample run:
#   $ python3 04_format_date.py
#   Output:
#   Parsed date: 2026-12-10
#   Long form: Thursday, 10 December 2026
#   Short form: 10/12/2026
#   US form: December 10, 2026
#   ISO form: 2026-12-10
