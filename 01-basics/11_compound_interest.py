# 11_compound_interest.py
# Topic: Basics - arithmetic with powers
# This program calculates compound interest.
# Amount A = P * (1 + r/100) ** t, and interest = A - P

principal = 1000  # change this value to try your own input
rate = 5          # annual interest rate in percent
years = 3         # time in years

amount = principal * (1 + rate / 100) ** years
interest = amount - principal

print("Principal: Rs", principal)
print("Rate:", rate, "% per year")
print("Time:", years, "years")
print("Amount after", years, "years: Rs", round(amount, 2))
print("Compound interest: Rs", round(interest, 2))

# Sample run:
#   $ python3 11_compound_interest.py
#   Output:
#   Principal: Rs 1000
#   Rate: 5 % per year
#   Time: 3 years
#   Amount after 3 years: Rs 1157.63
#   Compound interest: Rs 157.63
