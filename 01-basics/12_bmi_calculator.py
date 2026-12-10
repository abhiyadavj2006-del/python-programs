# 12_bmi_calculator.py
# Topic: Basics - if/elif conditions
# This program calculates Body Mass Index (BMI) and its category.
# BMI = weight (kg) / height (m) squared

weight = 70    # change this value to try your own input (in kg)
height = 1.75  # change this value to try your own input (in metres)

bmi = weight / (height ** 2)
print("Weight:", weight, "kg")
print("Height:", height, "m")
print("BMI:", round(bmi, 2))

if bmi < 18.5:
    print("Category: Underweight")
elif bmi < 25:
    print("Category: Normal weight")
elif bmi < 30:
    print("Category: Overweight")
else:
    print("Category: Obese")

# Sample run:
#   $ python3 12_bmi_calculator.py
#   Output:
#   Weight: 70 kg
#   Height: 1.75 m
#   BMI: 22.86
#   Category: Normal weight
