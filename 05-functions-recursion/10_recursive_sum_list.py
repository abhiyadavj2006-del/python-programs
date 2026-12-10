# 10_recursive_sum_list.py
# Topic: Recursion - summing a list without a loop
# This program adds up a list by recursion: the sum of a list
# is its first element plus the sum of the rest.

def recursive_sum(numbers):
    """Return the sum of a list, computed recursively."""
    if not numbers:  # empty list sums to 0
        return 0
    return numbers[0] + recursive_sum(numbers[1:])


numbers = [1, 2, 3, 4, 5]  # change these values to try your own input

print("List:", numbers)
print("Recursive sum:", recursive_sum(numbers))
print("Built-in sum() check:", sum(numbers))

# Sample run:
#   $ python3 10_recursive_sum_list.py
#   Output:
#   List: [1, 2, 3, 4, 5]
#   Recursive sum: 15
#   Built-in sum() check: 15
