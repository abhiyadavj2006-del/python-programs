# 08_temperature_converter.py
# Topic: Basics - arithmetic and type conversion
# This program converts Celsius to Fahrenheit and back.
# Formulas: F = (C x 9/5) + 32   and   C = (F - 32) x 5/9

celsius = 25  # change this value to try your own input

# Celsius to Fahrenheit
fahrenheit = (celsius * 9 / 5) + 32
print(celsius, "degrees Celsius =", fahrenheit, "degrees Fahrenheit")

# Fahrenheit back to Celsius (using the result above)
fahrenheit_value = 77  # change this value to try your own input
celsius_value = (fahrenheit_value - 32) * 5 / 9
print(fahrenheit_value, "degrees Fahrenheit =", celsius_value, "degrees Celsius")

# Sample run:
#   $ python3 08_temperature_converter.py
#   Output:
#   25 degrees Celsius = 77.0 degrees Fahrenheit
#   77 degrees Fahrenheit = 25.0 degrees Celsius
