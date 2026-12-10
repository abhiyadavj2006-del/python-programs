# 07_morse_code.py
# Topic: Utilities - Morse code translator
# This program converts text to Morse code and back, using a
# dictionary for letters and digits.

MORSE = {
    "A": ".-", "B": "-...", "C": "-.-.", "D": "-..", "E": ".",
    "F": "..-.", "G": "--.", "H": "....", "I": "..", "J": ".---",
    "K": "-.-", "L": ".-..", "M": "--", "N": "-.", "O": "---",
    "P": ".--.", "Q": "--.-", "R": ".-.", "S": "...", "T": "-",
    "U": "..-", "V": "...-", "W": ".--", "X": "-..-", "Y": "-.--",
    "Z": "--..", "0": "-----", "1": ".----", "2": "..---",
    "3": "...--", "4": "....-", "5": ".....", "6": "-....",
    "7": "--...", "8": "---..", "9": "----.",
}
REVERSE = {code: letter for letter, code in MORSE.items()}


def to_morse(text):
    """Convert text to Morse code (words separated by ' / ')."""
    return " / ".join(
        " ".join(MORSE[ch] for ch in word if ch in MORSE)
        for word in text.upper().split()
    )


def from_morse(code):
    """Convert Morse code back to text."""
    return "".join(
        "".join(REVERSE[symbol] for symbol in word.split())
        for word in code.split(" / ")
    )


print("SOS in Morse:", to_morse("SOS"))
print("HELLO in Morse:", to_morse("HELLO"))
print("... --- ... back to text:", from_morse("... --- ..."))

# Sample run:
#   $ python3 07_morse_code.py
#   Output:
#   SOS in Morse: ... --- ...
#   HELLO in Morse: .... . .-.. .-.. ---
#   ... --- ... back to text: SOS
