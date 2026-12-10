# 04_tip_calculator.py
# Topic: Utilities - tip and bill splitter
# This program adds a tip to a restaurant bill and splits the
# total evenly between a group of people.

bill = 1000       # change this value to try your own input (in Rs)
tip_percent = 15  # change this value to try your own input
people = 4        # change this value to try your own input

tip = bill * tip_percent / 100
total = bill + tip
per_person = total / people

print("Bill: Rs", bill)
print(f"Tip ({tip_percent}%): Rs", tip)
print("Total: Rs", total)
print(f"Each of {people} people pays: Rs", per_person)

# Sample run:
#   $ python3 04_tip_calculator.py
#   Output:
#   Bill: Rs 1000
#   Tip (15%): Rs 150.0
#   Total: Rs 1150.0
#   Each of 4 people pays: Rs 287.5
