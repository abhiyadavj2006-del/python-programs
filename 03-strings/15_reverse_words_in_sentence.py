# 15_reverse_words_in_sentence.py
# Topic: Strings - split() and reversed order
# This program reverses the ORDER of words in a sentence,
# without reversing the letters inside each word.

sentence = "Python is fun"  # change this value to try your own input

words = sentence.split()
reversed_sentence = " ".join(reversed(words))

print("Original:", sentence)
print("Words reversed:", reversed_sentence)

# Sample run:
#   $ python3 15_reverse_words_in_sentence.py
#   Output:
#   Original: Python is fun
#   Words reversed: fun is Python
