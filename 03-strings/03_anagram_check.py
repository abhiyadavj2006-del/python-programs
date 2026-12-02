# Anagram Check — Strings
# Checks whether two strings are anagrams
# (same letters, just in a different order).

# change these values to try your own input
word1 = "listen"
word2 = "silent"

# lowercase, remove spaces, then sort the letters
sorted1 = sorted(word1.lower().replace(" ", ""))
sorted2 = sorted(word2.lower().replace(" ", ""))

are_anagrams = sorted1 == sorted2

print("Word 1   :", word1)
print("Word 2   :", word2)
print("Anagrams?", are_anagrams)

# Sample run:
# $ python3 03_anagram_check.py
# Word 1   : listen
# Word 2   : silent
# Anagrams? True
