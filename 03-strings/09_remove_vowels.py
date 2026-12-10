# 09_remove_vowels.py
# Topic: Strings - filtering characters
# This program removes all vowels (a, e, i, o, u) from a string.

text = "Hello World"  # change this value to try your own input

vowels = "aeiouAEIOU"
result = ""
for ch in text:
    if ch not in vowels:
        result += ch

print("Original:", text)
print("Without vowels:", result)

# Sample run:
#   $ python3 09_remove_vowels.py
#   Output:
#   Original: Hello World
#   Without vowels: Hll Wrld
