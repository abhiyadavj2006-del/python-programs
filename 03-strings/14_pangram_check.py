# 14_pangram_check.py
# Topic: Strings - sets and the alphabet
# This program checks if a sentence is a pangram: a sentence that
# uses every letter of the alphabet at least once.

import string

sentence1 = "The quick brown fox jumps over the lazy dog"  # change this to try your own input
sentence2 = "Hello world"

alphabet = set(string.ascii_lowercase)

for sentence in (sentence1, sentence2):
    letters_used = set(sentence.lower())
    is_pangram = alphabet <= letters_used
    print(f"{sentence!r} -> pangram: {is_pangram}")

# Sample run:
#   $ python3 14_pangram_check.py
#   Output:
#   'The quick brown fox jumps over the lazy dog' -> pangram: True
#   'Hello world' -> pangram: False
