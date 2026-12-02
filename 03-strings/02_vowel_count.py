# Vowel and Consonant Count — Strings
# Counts how many vowels and consonants a string has.

# change this value to try your own input
text = "Hello World"

vowels = "aeiou"
vowel_count = 0
consonant_count = 0

for ch in text.lower():
    if ch in vowels:
        vowel_count += 1
    elif ch.isalpha():  # a letter that is not a vowel
        consonant_count += 1

print("String     :", text)
print("Vowels     :", vowel_count)
print("Consonants :", consonant_count)

# Sample run:
# $ python3 02_vowel_count.py
# String     : Hello World
# Vowels     : 3
# Consonants : 7
