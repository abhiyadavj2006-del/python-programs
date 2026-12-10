# 12_first_non_repeating_char.py
# Topic: Strings - counting with a dictionary
# This program finds the first character in a string that
# appears exactly once.

text = "swiss"  # change this value to try your own input

counts = {}
for ch in text:
    counts[ch] = counts.get(ch, 0) + 1

answer = None
for ch in text:
    if counts[ch] == 1:
        answer = ch
        break

print("String:", text)
print("Character counts:", counts)
print("First non-repeating character:", answer)

# Sample run:
#   $ python3 12_first_non_repeating_char.py
#   Output:
#   String: swiss
#   Character counts: {'s': 3, 'w': 1, 'i': 1}
#   First non-repeating character: w
