# Word Frequency Counter — Dictionaries
# Counts how often each word appears in a sentence, using a dict.

# change this value to try your own input
sentence = "the cat sat on the mat and the dog sat on the rug"

words = sentence.lower().split()
frequency = {}

for word in words:
    if word in frequency:
        frequency[word] += 1
    else:
        frequency[word] = 1

print("Sentence:", sentence)
print("Word frequencies:")
for word, count in frequency.items():
    print(f"  {word}: {count}")

# Sample run:
# $ python3 07_dict_word_frequency.py
# Sentence: the cat sat on the mat and the dog sat on the rug
# Word frequencies:
#   the: 4
#   cat: 1
#   sat: 2
#   on: 2
#   mat: 1
#   and: 1
#   dog: 1
#   rug: 1
