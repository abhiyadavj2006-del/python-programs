# 01_password_generator.py
# Topic: Utilities - random password generator
# This program builds a random password from letters, digits and
# symbols. It is seeded so the demo password is the same every
# run - remove the seed line for a fresh password each time.

import random
import string

random.seed(42)  # fixed seed so the demo is the same every run
length = 12  # change this value to try your own input

characters = string.ascii_letters + string.digits + string.punctuation
password = "".join(random.choice(characters) for _ in range(length))

print("Generated password:", password)
print("Length:", len(password))

# Sample run:
#   $ python3 01_password_generator.py
#   Output:
#   Generated password: >odJFCrn](l.
#   Length: 12
