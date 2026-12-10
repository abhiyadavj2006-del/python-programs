# 09_read_file_reverse.py
# Topic: File Handling - reading a file in reverse line order
# This program writes a few lines to a file, then prints them
# back in reverse order (last line first).
# The demo file lives in a temporary folder.

import tempfile
from pathlib import Path

lines = ["First line", "Second line", "Third line", "Fourth line"]  # change these to try your own input

with tempfile.TemporaryDirectory() as tmp:
    path = Path(tmp) / "lines.txt"
    path.write_text("\n".join(lines) + "\n")

    print("File contents (normal order):")
    print(path.read_text(), end="")

    print("File contents (reversed order):")
    for line in reversed(path.read_text().splitlines()):
        print(line)

# Sample run:
#   $ python3 09_read_file_reverse.py
#   Output:
#   File contents (normal order):
#   First line
#   Second line
#   Third line
#   Fourth line
#   File contents (reversed order):
#   Fourth line
#   Third line
#   Second line
#   First line
