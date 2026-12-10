# 14_nested_dict.py
# Topic: Dictionaries - dictionaries inside dictionaries
# This program stores each student's subject marks in a nested
# dictionary and prints every student's average.

students = {  # change these values to try your own input
    "Asha": {"Maths": 85, "Science": 90},
    "Rahul": {"Maths": 78, "Science": 82},
}

for name, subjects in students.items():
    average = sum(subjects.values()) / len(subjects)
    print(name, "->", subjects, "| Average:", average)

# Sample run:
#   $ python3 14_nested_dict.py
#   Output:
#   Asha -> {'Maths': 85, 'Science': 90} | Average: 87.5
#   Rahul -> {'Maths': 78, 'Science': 82} | Average: 80.0
