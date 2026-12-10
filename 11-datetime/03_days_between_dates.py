# 03_days_between_dates.py
# Topic: Date and Time - subtracting dates
# This program finds how many days lie between two dates by
# subtracting date objects, which gives a timedelta.

from datetime import date

start = date(2026, 1, 1)    # change this value to try your own input
end = date(2026, 12, 10)    # change this value to try your own input

difference = end - start
print("Start date:", start)
print("End date:", end)
print("Days between:", difference.days, "days")
print("Weeks between:", round(difference.days / 7, 1), "weeks")

# Sample run:
#   $ python3 03_days_between_dates.py
#   Output:
#   Start date: 2026-01-01
#   End date: 2026-12-10
#   Days between: 343 days
#   Weeks between: 49.0 weeks
