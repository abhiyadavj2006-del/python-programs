# 04_collatz_sequence.py
# Topic: Math and Number Theory - the Collatz conjecture
# This program builds the Collatz sequence: start from n; if it
# is even, halve it, if it is odd, take 3n + 1. Repeat until 1.

def collatz(n):
    """Return the Collatz sequence starting from n."""
    sequence = [n]
    while n != 1:
        if n % 2 == 0:
            n = n // 2
        else:
            n = 3 * n + 1
        sequence.append(n)
    return sequence


n = 6  # change this value to try your own input

sequence = collatz(n)
print("Collatz sequence from", n, ":")
print(sequence)
print("Steps to reach 1:", len(sequence) - 1)

# Sample run:
#   $ python3 04_collatz_sequence.py
#   Output:
#   Collatz sequence from 6 :
#   [6, 3, 10, 5, 16, 8, 4, 2, 1]
#   Steps to reach 1: 8
