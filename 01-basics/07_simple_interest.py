# 07_simple_interest.py
# Topic: Basics - arithmetic with a real-world formula
# This program calculates simple interest using the formula:
# Simple Interest = (Principal x Rate x Time) / 100

principal = 10000  # P: amount of money (in rupees)
rate = 5           # R: rate of interest per year (in %)
time = 2           # T: time period (in years)

simple_interest = (principal * rate * time) / 100
total_amount = principal + simple_interest

print("Principal (P) =", principal)
print("Rate (R)      =", rate, "%")
print("Time (T)      =", time, "years")
print("Simple Interest =", simple_interest)
print("Total Amount (P + SI) =", total_amount)

# Sample run:
#   $ python3 07_simple_interest.py
#   Output:
#   Principal (P) = 10000
#   Rate (R)      = 5 %
#   Time (T)      = 2 years
#   Simple Interest = 1000.0
#   Total Amount (P + SI) = 11000.0
