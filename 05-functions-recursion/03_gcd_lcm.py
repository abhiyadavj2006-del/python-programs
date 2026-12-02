# GCD and LCM — Functions
# GCD by Euclid's algorithm, LCM from the GCD.

def gcd(a, b):
    """Greatest Common Divisor using Euclid's algorithm."""
    while b != 0:
        a, b = b, a % b
    return a

def lcm(a, b):
    """Least Common Multiple, using the GCD."""
    return (a * b) // gcd(a, b)

# change these values to try your own input
num1 = 12
num2 = 18

print(f"Numbers: {num1} and {num2}")
print(f"GCD = {gcd(num1, num2)}")
print(f"LCM = {lcm(num1, num2)}")

# Sample run:
# $ python3 03_gcd_lcm.py
# Numbers: 12 and 18
# GCD = 6
# LCM = 36
