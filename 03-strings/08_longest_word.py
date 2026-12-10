# 08_longest_word.py
# Topic: Strings - splitting and max()
# This program finds the longest word in a sentence.

sentence = "Python is a powerful programming language"  # change this to try your own input

words = sentence.split()
longest = max(words, key=len)

print("Sentence:", sentence)
print("Words:", words)
print("Longest word:", longest, "with", len(longest), "letters")

# Sample run:
#   $ python3 08_longest_word.py
#   Output:
#   Sentence: Python is a powerful programming language
#   Words: ['Python', 'is', 'a', 'powerful', 'programming', 'language']
#   Longest word: programming with 11 letters
