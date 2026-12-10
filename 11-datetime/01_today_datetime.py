# 01_today_datetime.py
# Topic: Date and Time - datetime and strftime
# This program shows the datetime module: the current date and
# time, and how to format a date in different ways with strftime.
# The demo uses a fixed date so the sample output is exact;
# the last line prints today's real date, which changes daily.

from datetime import datetime, date

demo = datetime(2026, 12, 10, 15, 30, 45)  # a fixed demo date
print("Demo datetime:", demo)
print("Year:", demo.year, "| Month:", demo.month, "| Day:", demo.day)
print("Time:", demo.strftime("%H:%M:%S"))
print("Formatted (day month year):", demo.strftime("%d %B %Y"))
print("Formatted (MM/DD/YYYY):", demo.strftime("%m/%d/%Y"))
print("Weekday:", demo.strftime("%A"))

print("Today (real date):", date.today())

# Sample run:
#   $ python3 01_today_datetime.py
#   Output:
#   Demo datetime: 2026-12-10 15:30:45
#   Year: 2026 | Month: 12 | Day: 10
#   Time: 15:30:45
#   Formatted (day month year): 10 December 2026
#   Formatted (MM/DD/YYYY): 12/10/2026
#   Weekday: Thursday
#   Today (real date): <the date you run it on>
