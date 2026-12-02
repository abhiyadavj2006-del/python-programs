# 04_json_save_load.py
# Topic: File Handling - JSON files with the json module
# What it does: Saves a Python dictionary to data.json (in this same folder)
# using the json module, then loads it back and prints it.

import json
import os

# Always work with the file next to this script, wherever it is run from
FILE_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "data.json")

# --- Step 1: Save a dictionary to data.json ---
# change this value to try your own input
student = {
    "name": "Abhi Yadav",
    "roll": 101,
    "branch": "CSE",
    "year": 2,
    "subjects": ["Python", "DSA", "DBMS", "COA"],
    "marks": {"Python": 85, "DSA": 90, "DBMS": 78},
}

with open(FILE_PATH, "w") as f:
    json.dump(student, f, indent=2)   # indent=2 makes it human-readable

print("Saved student data to data.json")

# --- Step 2: Load it back and print it ---
with open(FILE_PATH, "r") as f:
    loaded = json.load(f)

print("\n--- Data loaded from data.json ---")
print(f"Name     : {loaded['name']}")
print(f"Roll     : {loaded['roll']}")
print(f"Branch   : {loaded['branch']}, Year {loaded['year']}")
print(f"Subjects : {', '.join(loaded['subjects'])}")
print(f"Marks    : {loaded['marks']}")

# Sample run (python3 04_json_save_load.py):
# Saved student data to data.json
#
# --- Data loaded from data.json ---
# Name     : Abhi Yadav
# Roll     : 101
# Branch   : CSE, Year 2
# Subjects : Python, DSA, DBMS, COA
# Marks    : {'Python': 85, 'DSA': 90, 'DBMS': 78}
