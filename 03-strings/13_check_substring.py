# 13_check_substring.py
# Topic: Strings - the 'in' operator and find()
# This program checks whether one string appears inside another,
# and where it starts.

text = "Python is a powerful programming language"  # change this to try your own input
sub1 = "powerful"
sub2 = "java"

print("Text:", text)
print(f"'{sub1}' in text:", sub1 in text, "| position:", text.find(sub1))
print(f"'{sub2}' in text:", sub2 in text, "| position:", text.find(sub2))

# Sample run:
#   $ python3 13_check_substring.py
#   Output:
#   Text: Python is a powerful programming language
#   'powerful' in text: True | position: 12
#   'java' in text: False | position: -1
