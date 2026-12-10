# 03_replace_words.py
# Topic: Regex - re.sub()
# This program replaces every occurrence of a word with another
# word, using re.sub(). The pattern \b...\b matches whole words
# only, so "cats" is not touched when replacing "cat".

import re

text = "The cat sat on the cat mat."  # change this value to try your own input

replaced = re.sub(r"\bcat\b", "dog", text)
print("Original:", text)
print("Replaced:", replaced)

shouty = re.sub(r"[aeiou]", "*", "hello world")
print("Vowels replaced with *:", shouty)

# Sample run:
#   $ python3 03_replace_words.py
#   Output:
#   Original: The cat sat on the cat mat.
#   Replaced: The dog sat on the dog mat.
#   Vowels replaced with *: h*ll* w*rld
