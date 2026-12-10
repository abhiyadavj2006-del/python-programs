# 11_string_compression.py
# Topic: Strings - run-length encoding
# This program compresses a string by counting runs of the same
# character: "aaabbbcccaaa" becomes "a3b3c3a3".

text = "aaabbbcccaaa"  # change this value to try your own input

compressed = ""
count = 1
for i in range(1, len(text) + 1):
    if i < len(text) and text[i] == text[i - 1]:
        count += 1
    else:
        compressed += text[i - 1] + str(count)
        count = 1

print("Original:", text)
print("Compressed:", compressed)

# Sample run:
#   $ python3 11_string_compression.py
#   Output:
#   Original: aaabbbcccaaa
#   Compressed: a3b3c3a3
