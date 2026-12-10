# 14_simple_calculator.py
# Topic: Basics - functions and if/elif
# This program is a simple calculator: add, subtract, multiply,
# divide and modulo, chosen by an operator character.

def calculate(a, b, op):
    """Return the result of a <op> b for op in + - * / %."""
    if op == "+":
        return a + b
    elif op == "-":
        return a - b
    elif op == "*":
        return a * b
    elif op == "/":
        return a / b
    elif op == "%":
        return a % b
    else:
        return "Unknown operator"


a = 12  # change this value to try your own input
b = 4   # change this value to try your own input

for op in ["+", "-", "*", "/", "%"]:
    print(a, op, b, "=", calculate(a, b, op))

# Sample run:
#   $ python3 14_simple_calculator.py
#   Output:
#   12 + 4 = 16
#   12 - 4 = 8
#   12 * 4 = 48
#   12 / 4 = 3.0
#   12 % 4 = 0
