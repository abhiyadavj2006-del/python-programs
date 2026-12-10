# 05_copy_file.py
# Topic: File Handling - copying a file with shutil
# This program writes a sample file, copies it with shutil.copy(),
# then reads both files back and checks the copy matches.
# The demo files live in a temporary folder, so nothing extra
# is left behind in this folder.

import shutil
import tempfile
from pathlib import Path

with tempfile.TemporaryDirectory() as tmp:
    source = Path(tmp) / "source.txt"
    backup = Path(tmp) / "source_copy.txt"

    source.write_text("Hello, file copy!\nLine two.\n")
    shutil.copy(source, backup)

    original = source.read_text()
    copied = backup.read_text()
    print("Original file:", repr(original))
    print("Copied file:  ", repr(copied))
    print("Copy successful: contents match." if original == copied else "Copy failed!")

# Sample run:
#   $ python3 05_copy_file.py
#   Output:
#   Original file: 'Hello, file copy!\nLine two.\n'
#   Copied file:   'Hello, file copy!\nLine two.\n'
#   Copy successful: contents match.
