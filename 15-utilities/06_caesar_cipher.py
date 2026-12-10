# 06_caesar_cipher.py
# Topic: Utilities - Caesar cipher (shift cipher)
# This program encrypts a message by shifting every letter by a
# fixed amount (here 3: a -> d, b -> e, ...), and decrypts it back.

def caesar(text, shift):
    """Shift every letter by shift places, keeping case."""
    result = ""
    for ch in text:
        if ch.isalpha():
            base = ord("A") if ch.isupper() else ord("a")
            result += chr((ord(ch) - base + shift) % 26 + base)
        else:
            result += ch
    return result


message = "hello"  # change this value to try your own input
shift = 3          # change this value to try your own input

encrypted = caesar(message, shift)
decrypted = caesar(encrypted, -shift)

print("Original:", message)
print(f"Encrypted (shift {shift}):", encrypted)
print("Decrypted back:", decrypted)

# Sample run:
#   $ python3 06_caesar_cipher.py
#   Output:
#   Original: hello
#   Encrypted (shift 3): khoor
#   Decrypted back: hello
