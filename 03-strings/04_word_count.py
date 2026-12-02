# Word Count — Strings
# Counts the words in a sentence.

# change this value to try your own input
sentence = "Python is fun and easy to learn"

# split() breaks the sentence at whitespace and drops extra spaces
words = sentence.split()
word_count = len(words)

print("Sentence :", sentence)
print("Words    :", words)
print("Word count:", word_count)

# Sample run:
# $ python3 04_word_count.py
# Sentence : Python is fun and easy to learn
# Words    : ['Python', 'is', 'fun', 'and', 'easy', 'to', 'learn']
# Word count: 7
