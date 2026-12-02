# 01_class_student.py
# Topic: OOP - Classes and Objects
# What it does: Defines a Student class with name, roll number and marks,
# and a method that prints the student's grade based on the marks.

class Student:
    """A simple class to store a student's details."""

    def __init__(self, name, roll_number, marks):
        self.name = name              # student's name
        self.roll_number = roll_number  # roll number
        self.marks = marks            # marks out of 100

    def show_grade(self):
        """Print the student's grade based on marks."""
        if self.marks >= 90:
            grade = "A"
        elif self.marks >= 75:
            grade = "B"
        elif self.marks >= 60:
            grade = "C"
        elif self.marks >= 40:
            grade = "D"
        else:
            grade = "F"

        print(f"Name       : {self.name}")
        print(f"Roll No.   : {self.roll_number}")
        print(f"Marks      : {self.marks}")
        print(f"Grade      : {grade}")


# --- Demo (no input needed) ---
# change this value to try your own input
student1 = Student("Abhi Yadav", 101, 85)
student1.show_grade()

print()

# change this value to try your own input
student2 = Student("Priya Sharma", 102, 92)
student2.show_grade()

# Sample run (python3 01_class_student.py):
# Name       : Abhi Yadav
# Roll No.   : 101
# Marks      : 85
# Grade      : B
#
# Name       : Priya Sharma
# Roll No.   : 102
# Marks      : 92
# Grade      : A
