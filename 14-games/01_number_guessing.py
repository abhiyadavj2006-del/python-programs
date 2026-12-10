# 01_number_guessing.py
# Topic: Games - number guessing with fixed demo guesses
# This program picks a secret number (seeded so the demo is the
# same every run) and plays through a fixed list of guesses,
# printing "too low" / "too high" hints until it is found.

import random

random.seed(42)  # fixed seed so the demo is the same every run
secret = random.randint(1, 100)
guesses = [50, 75, 90, 82]  # change these values to try your own input

print("I picked a number between 1 and 100. Guess it!")
for attempt, guess in enumerate(guesses, start=1):
    if guess < secret:
        print(f"Try {attempt}: {guess} -> Too low!")
    elif guess > secret:
        print(f"Try {attempt}: {guess} -> Too high!")
    else:
        print(f"Try {attempt}: {guess} -> Correct! The number was {secret}.")
        print(f"You found it in {attempt} tries.")
        break

# Sample run:
#   $ python3 01_number_guessing.py
#   Output:
#   I picked a number between 1 and 100. Guess it!
#   Try 1: 50 -> Too low!
#   Try 2: 75 -> Too low!
#   Try 3: 90 -> Too high!
#   Try 4: 82 -> Correct! The number was 82.
#   You found it in 4 tries.
