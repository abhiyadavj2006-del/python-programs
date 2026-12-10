# 07_csv_filter.py
# Topic: File Handling - filtering rows of a CSV file
# This program writes a small CSV of student marks, reads it back,
# and prints only the students who scored 80 or more.
# The demo file lives in a temporary folder.

import csv
import tempfile
from pathlib import Path

rows = [  # change these values to try your own input
    {"name": "Asha", "marks": 88},
    {"name": "Rahul", "marks": 72},
    {"name": "Meera", "marks": 95},
    {"name": "Arjun", "marks": 65},
]

with tempfile.TemporaryDirectory() as tmp:
    path = Path(tmp) / "students.csv"
    with open(path, "w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=["name", "marks"])
        writer.writeheader()
        writer.writerows(rows)

    print("Students with marks >= 80:")
    with open(path, newline="") as f:
        for row in csv.DictReader(f):
            if int(row["marks"]) >= 80:
                print(" ", row["name"], "-", row["marks"])

# Sample run:
#   $ python3 07_csv_filter.py
#   Output:
#   Students with marks >= 80:
#     Asha - 88
#     Meera - 95
