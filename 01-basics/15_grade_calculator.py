# 15_grade_calculator.py
# Topic: Basics - average and if/elif grading
# This program finds the total, average and grade from a list of marks.

marks = [78, 85, 90, 66, 88]  # change these values to try your own input

total = sum(marks)
average = total / len(marks)

if average >= 90:
    grade = "A"
elif average >= 80:
    grade = "B"
elif average >= 70:
    grade = "C"
elif average >= 60:
    grade = "D"
else:
    grade = "F"

print("Marks:", marks)
print("Total:", total, "/", len(marks) * 100)
print("Average:", average)
print("Grade:", grade)

# Sample run:
#   $ python3 15_grade_calculator.py
#   Output:
#   Marks: [78, 85, 90, 66, 88]
#   Total: 407 / 500
#   Average: 81.4
#   Grade: B
