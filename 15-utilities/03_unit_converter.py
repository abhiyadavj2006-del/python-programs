# 03_unit_converter.py
# Topic: Utilities - unit converter functions
# This program converts between units: kilometres to miles,
# kilograms to pounds, and Celsius to Fahrenheit.

def km_to_miles(km):
    return km * 0.621371


def kg_to_pounds(kg):
    return kg * 2.20462


def celsius_to_fahrenheit(c):
    return c * 9 / 5 + 32


print("10 km =", round(km_to_miles(10), 2), "miles")
print("70 kg =", round(kg_to_pounds(70), 2), "pounds")
print("100 C =", celsius_to_fahrenheit(100), "F")
print("0 C =", celsius_to_fahrenheit(0), "F")

# Sample run:
#   $ python3 03_unit_converter.py
#   Output:
#   10 km = 6.21 miles
#   70 kg = 154.32 pounds
#   100 C = 212.0 F
#   0 C = 32.0 F
