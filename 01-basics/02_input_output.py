# 02_input_output.py
# Topic: Basics - taking input from the user
# This program asks for the user's name and age using input()
# and prints a personalised greeting.
# NOTE: this is the only program in this set that uses input().

name = input("Enter your name: ")
age = int(input("Enter your age: "))

print("Hello,", name + "!")
print("You are", age, "years old.")
print("Nice to meet you!")

# Sample run:
#   $ printf 'Abhi\n20\n' | python3 02_input_output.py
#   Input (piped stdin):
#     Abhi
#     20
#   Output:
#   Enter your name: Enter your age: Hello, Abhi!
#   You are 20 years old.
#   Nice to meet you!
