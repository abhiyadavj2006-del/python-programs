# 05_random_quote_generator.py
# Topic: Utilities - random quote picker
# This program picks a random quote from a list (seeded, so the
# demo shows the same quote every run).

import random

random.seed(3)  # fixed seed so the demo is the same every run

quotes = [  # change these values to try your own input
    "The only way to do great work is to love what you do. - Steve Jobs",
    "Code is like humor. When you have to explain it, it's bad. - Cory House",
    "First, solve the problem. Then, write the code. - John Johnson",
    "Simplicity is the soul of efficiency. - Austin Freeman",
]

print("Quote of the day:")
print(random.choice(quotes))

# Sample run:
#   $ python3 05_random_quote_generator.py
#   Output:
#   Quote of the day:
#   Code is like humor. When you have to explain it, it's bad. - Cory House
