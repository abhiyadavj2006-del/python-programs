# 03_csv_read_write.py
# Topic: File Handling - CSV files with the csv module
# What it does: Writes student records to students.csv (in this same folder)
# using the csv module, then reads them back and prints them.

import csv
import os

# Always work with the file next to this script, wherever it is run from
FILE_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "students.csv")

# --- Step 1: Write student records to the CSV file ---
# change this value to try your own input
students = [
    {"name": "Abhi Yadav", "roll": 101, "marks": 85},
    {"name": "Priya Sharma", "roll": 102, "marks": 92},
    {"name": "Rahul Verma", "roll": 103, "marks": 78},
]

with open(FILE_PATH, "w", newline="") as f:
    writer = csv.DictWriter(f, fieldnames=["name", "roll", "marks"])
    writer.writeheader()        # first row: column names
    writer.writerows(students)

print(f"Wrote {len(students)} records to students.csv")

# --- Step 2: Read the CSV file back ---
print("\n--- Records read from students.csv ---")
with open(FILE_PATH, "r", newline="") as f:
    reader = csv.DictReader(f)
    for row in reader:
        print(f"Name: {row['name']}, Roll: {row['roll']}, Marks: {row['marks']}")

# Sample run (python3 03_csv_read_write.py):
# Wrote 3 records to students.csv
#
# --- Records read from students.csv ---
# Name: Abhi Yadav, Roll: 101, Marks: 85
# Name: Priya Sharma, Roll: 102, Marks: 92
# Name: Rahul Verma, Roll: 103, Marks: 78
