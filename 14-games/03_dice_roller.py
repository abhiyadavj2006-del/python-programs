# 03_dice_roller.py
# Topic: Games - rolling dice with random
# This program rolls two dice five times (seeded, so the demo
# is the same every run) and prints each roll and its total.

import random

random.seed(42)  # fixed seed so the demo is the same every run

for roll in range(1, 6):
    die1 = random.randint(1, 6)
    die2 = random.randint(1, 6)
    total = die1 + die2
    print(f"Roll {roll}: {die1} + {die2} = {total}")

# Sample run:
#   $ python3 03_dice_roller.py
#   Output:
#   Roll 1: 6 + 1 = 7
#   Roll 2: 1 + 6 = 7
#   Roll 3: 3 + 2 = 5
#   Roll 4: 2 + 2 = 4
#   Roll 5: 6 + 1 = 7
