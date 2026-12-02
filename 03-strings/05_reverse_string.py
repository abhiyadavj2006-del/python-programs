# Reverse a String (Two Ways) — Strings
# Reverses a string using slicing and using a loop.

# change this value to try your own input
text = "Python"

# Way 1: slicing with a step of -1
reversed_slicing = text[::-1]

# Way 2: build the reversed string one character at a time
reversed_loop = ""
for ch in text:
    reversed_loop = ch + reversed_loop

print("Original        :", text)
print("Reversed (slice):", reversed_slicing)
print("Reversed (loop) :", reversed_loop)

# Sample run:
# $ python3 05_reverse_string.py
# Original        : Python
# Reversed (slice): nohtyP
# Reversed (loop) : nohtyP
