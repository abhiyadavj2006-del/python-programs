# 08_pickle_save_load.py
# Topic: File Handling - saving Python objects with pickle
# This program saves a dictionary (a real Python object, not
# just text) to a binary file with pickle, then loads it back.
# The demo file lives in a temporary folder.

import pickle
import tempfile
from pathlib import Path

student = {"name": "Asha", "marks": [85, 90, 78], "passed": True}  # change this to try your own input

with tempfile.TemporaryDirectory() as tmp:
    path = Path(tmp) / "student.pkl"
    with open(path, "wb") as f:
        pickle.dump(student, f)

    with open(path, "rb") as f:
        loaded = pickle.load(f)

print("Saved: ", student)
print("Loaded:", loaded)
print("Same object back:", loaded == student)

# Sample run:
#   $ python3 08_pickle_save_load.py
#   Output:
#   Saved:  {'name': 'Asha', 'marks': [85, 90, 78], 'passed': True}
#   Loaded: {'name': 'Asha', 'marks': [85, 90, 78], 'passed': True}
#   Same object back: True
