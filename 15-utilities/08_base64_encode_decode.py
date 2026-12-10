# 08_base64_encode_decode.py
# Topic: Utilities - Base64 encoding and decoding
# This program encodes text to Base64 (the safe ASCII form used
# in emails and URLs) and decodes it back to the original text.

import base64

text = "Hello, World!"  # change this value to try your own input

encoded = base64.b64encode(text.encode("utf-8")).decode("utf-8")
decoded = base64.b64decode(encoded).decode("utf-8")

print("Original:", text)
print("Base64 encoded:", encoded)
print("Decoded back:", decoded)
print("Round trip OK:", decoded == text)

# Sample run:
#   $ python3 08_base64_encode_decode.py
#   Output:
#   Original: Hello, World!
#   Base64 encoded: SGVsbG8sIFdvcmxkIQ==
#   Decoded back: Hello, World!
#   Round trip OK: True
