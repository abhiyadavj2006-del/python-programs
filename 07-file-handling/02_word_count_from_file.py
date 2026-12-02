# 02_word_count_from_file.py
# Topic: File Handling - Counting words, lines and characters
# What it does: Creates a sample text file (in this same folder),
# then counts and prints its words, lines and characters.

import os

# Always work with the file next to this script, wherever it is run from
FILE_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "sample_text.txt")

# --- Step 1: Create the sample file ---
# change this value to try your own input
sample_text = (
    "Python is a simple and powerful programming language.\n"
    "It is used for web development, data science and AI.\n"
    "Learning Python opens many doors for a CSE student.\n"
)

with open(FILE_PATH, "w") as f:
    f.write(sample_text)

print("Created sample_text.txt")

# --- Step 2: Read it and count words, lines and characters ---
with open(FILE_PATH, "r") as f:
    content = f.read()

lines = content.splitlines()          # list of lines (no trailing \n)
words = content.split()               # split on any whitespace
chars = len(content)                  # every character, including \n

print(f"Lines      : {len(lines)}")
print(f"Words      : {len(words)}")
print(f"Characters : {chars}")

# Sample run (python3 02_word_count_from_file.py):
# Created sample_text.txt
# Lines      : 3
# Words      : 27
# Characters : 159
