# 01_read_write_file.py
# Topic: File Handling - Writing and reading a text file
# What it does: Writes a few lines to sample.txt (in this same folder),
# then reads the file back and prints its contents.

import os

# Always work with the file next to this script, wherever it is run from
FILE_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "sample.txt")

# --- Step 1: Write some lines to the file ---
# change this value to try your own input
lines = [
    "Hello, Python!\n",
    "This file was created by 01_read_write_file.py\n",
    "File handling is easy once you try it.\n",
]

with open(FILE_PATH, "w") as f:
    f.writelines(lines)

print(f"Written {len(lines)} lines to sample.txt")

# --- Step 2: Read the file back and print it ---
print("\n--- Contents of sample.txt ---")
with open(FILE_PATH, "r") as f:
    content = f.read()
    print(content, end="")

# Sample run (python3 01_read_write_file.py):
# Written 3 lines to sample.txt
#
# --- Contents of sample.txt ---
# Hello, Python!
# This file was created by 01_read_write_file.py
# File handling is easy once you try it.
