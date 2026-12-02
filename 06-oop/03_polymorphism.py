# 03_polymorphism.py
# Topic: OOP - Polymorphism
# What it does: Different classes (Dog, Cat, Cow) all define a method
# called speak(). The same method call behaves differently for each class.

class Dog:
    def speak(self):
        return "Woof! Woof!"


class Cat:
    def speak(self):
        return "Meow!"


class Cow:
    def speak(self):
        return "Moo!"


def animal_sound(animal):
    """Works with ANY object that has a speak() method."""
    print(animal.speak())


# --- Demo (no input needed) ---
# change this value to try your own input
animals = [Dog(), Cat(), Cow()]

for animal in animals:
    # same method name, different behaviour for each class
    print(f"{animal.__class__.__name__} says: {animal.speak()}")

print()
print("Using one common function for all animals:")
for animal in animals:
    animal_sound(animal)

# Sample run (python3 03_polymorphism.py):
# Dog says: Woof! Woof!
# Cat says: Meow!
# Cow says: Moo!
#
# Using one common function for all animals:
# Woof! Woof!
# Meow!
# Moo!
