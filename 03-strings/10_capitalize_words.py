# 10_capitalize_words.py
# Topic: Strings - capitalize() and join()
# This program capitalizes the first letter of every word
# in a sentence (title case, built by hand).

text = "hello world from python"  # change this value to try your own input

words = text.split()
capitalized = [word.capitalize() for word in words]
result = " ".join(capitalized)

print("Original:", text)
print("Capitalized:", result)

# Sample run:
#   $ python3 10_capitalize_words.py
#   Output:
#   Original: hello world from python
#   Capitalized: Hello World From Python
