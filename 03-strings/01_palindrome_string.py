# Palindrome String — Strings
# Checks whether a string reads the same forwards and backwards,
# ignoring case and spaces.

# change this value to try your own input
text = "A man a plan a canal Panama"

# keep only letters/digits and make everything lowercase
cleaned = "".join(ch.lower() for ch in text if ch.isalnum())

is_palindrome = cleaned == cleaned[::-1]

print("Original :", text)
print("Cleaned  :", cleaned)
print("Palindrome?", is_palindrome)

# Sample run:
# $ python3 01_palindrome_string.py
# Original : A man a plan a canal Panama
# Cleaned  : amanaplanacanalpanama
# Palindrome? True
