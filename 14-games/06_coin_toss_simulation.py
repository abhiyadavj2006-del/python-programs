# 06_coin_toss_simulation.py
# Topic: Games - coin toss simulation and probability
# This program tosses a coin 100 times (seeded, so the demo is
# the same every run) and compares the result with the expected
# 50/50 split.

import random

random.seed(7)  # fixed seed so the demo is the same every run
tosses = 100  # change this value to try your own input

heads = sum(1 for _ in range(tosses) if random.choice(["Heads", "Tails"]) == "Heads")
tails = tosses - heads

print(f"After {tosses} tosses:")
print("Heads:", heads, f"({heads / tosses * 100:.0f}%)")
print("Tails:", tails, f"({tails / tosses * 100:.0f}%)")
print("Expected: 50 Heads, 50 Tails (50% each)")

# Sample run:
#   $ python3 06_coin_toss_simulation.py
#   Output:
#   After 100 tosses:
#   Heads: 51 (51%)
#   Tails: 49 (49%)
#   Expected: 50 Heads, 50 Tails (50% each)
