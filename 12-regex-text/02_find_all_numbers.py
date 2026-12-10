# 02_find_all_numbers.py
# Topic: Regex - re.findall()
# This program pulls every number out of a sentence with
# re.findall() and the pattern \d+ (one or more digits).

import re

text = "Order 12 items for Rs 499, delivery in 3 days"  # change this value to try your own input

numbers = re.findall(r"\d+", text)
print("Text:", text)
print("Numbers found:", numbers)
print("As integers:", [int(n) for n in numbers])
print("Their sum:", sum(int(n) for n in numbers))

# Sample run:
#   $ python3 02_find_all_numbers.py
#   Output:
#   Text: Order 12 items for Rs 499, delivery in 3 days
#   Numbers found: ['12', '499', '3']
#   As integers: [12, 499, 3]
#   Their sum: 514
