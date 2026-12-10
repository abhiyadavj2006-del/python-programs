# 17_average_of_numbers.py
# Topic: Basics - sum and len
# This program finds the average of a list of numbers without using
# statistics module, just sum() and len().

numbers = [10, 20, 30, 40, 50]  # change these values to try your own input

total = sum(numbers)
count = len(numbers)
average = total / count

print("Numbers:", numbers)
print("Count:", count)
print("Sum:", total)
print("Average:", average)

# Sample run:
#   $ python3 17_average_of_numbers.py
#   Output:
#   Numbers: [10, 20, 30, 40, 50]
#   Count: 5
#   Sum: 150
#   Average: 30.0
