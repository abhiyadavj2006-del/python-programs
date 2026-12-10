# 02_emi_calculator.py
# Topic: Utilities - EMI (loan) calculator
# This program calculates the Equated Monthly Instalment for a
# loan: EMI = P * r * (1+r)^n / ((1+r)^n - 1), where r is the
# monthly interest rate and n is the number of months.

principal = 500000  # change this value to try your own input (loan amount in Rs)
annual_rate = 9      # change this value to try your own input (percent per year)
months = 24          # change this value to try your own input

monthly_rate = annual_rate / 12 / 100
emi = principal * monthly_rate * (1 + monthly_rate) ** months / ((1 + monthly_rate) ** months - 1)
total_paid = emi * months

print("Loan amount: Rs", principal)
print("Annual interest rate:", annual_rate, "%")
print("Tenure:", months, "months")
print("Monthly EMI: Rs", round(emi, 2))
print("Total amount paid: Rs", round(total_paid, 2))
print("Total interest: Rs", round(total_paid - principal, 2))

# Sample run:
#   $ python3 02_emi_calculator.py
#   Output:
#   Loan amount: Rs 500000
#   Annual interest rate: 9 %
#   Tenure: 24 months
#   Monthly EMI: Rs 22842.37
#   Total amount paid: Rs 548216.91
#   Total interest: Rs 48216.91
