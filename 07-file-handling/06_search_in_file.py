# 06_search_in_file.py
# Topic: File Handling - searching for a word in a file
# This program writes a sample file, then prints every line
# that contains a given word, with its line number.
# The demo file lives in a temporary folder.

import tempfile
from pathlib import Path

lines = [  # change these lines to try your own input
    "Python is easy to learn.",
    "Java is also popular.",
    "I love Python programming.",
    "Python runs everywhere.",
]
word = "Python"  # change this value to try your own input

with tempfile.TemporaryDirectory() as tmp:
    path = Path(tmp) / "notes.txt"
    path.write_text("\n".join(lines))

    print(f"Lines containing {word!r}:")
    with open(path) as f:
        for number, line in enumerate(f, start=1):
            if word in line:
                print(f"  Line {number}: {line.rstrip()}")

# Sample run:
#   $ python3 06_search_in_file.py
#   Output:
#   Lines containing 'Python':
#     Line 1: Python is easy to learn.
#     Line 3: I love Python programming.
#     Line 4: Python runs everywhere.
