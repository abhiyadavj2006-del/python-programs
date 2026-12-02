# Remove Duplicate Characters — Strings
# Removes duplicate characters from a string, keeping the first
# occurrence of each character in order.

# change this value to try your own input
text = "programming"

result = ""
for ch in text:
    if ch not in result:  # only add a character the first time we see it
        result += ch

print("Original :", text)
print("No dupes :", result)

# Sample run:
# $ python3 06_remove_duplicates.py
# Original : programming
# No dupes : progamin
