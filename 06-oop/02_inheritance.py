# 02_inheritance.py
# Topic: OOP - Inheritance
# What it does: A Vehicle base class is inherited by Car and Bike classes.
# Each child class reuses the parent's attributes and adds its own.

class Vehicle:
    """Base class for all vehicles."""

    def __init__(self, brand, speed):
        self.brand = brand    # e.g. "Honda"
        self.speed = speed    # top speed in km/h

    def show_info(self):
        print(f"Brand: {self.brand}, Top speed: {self.speed} km/h")


class Car(Vehicle):
    """Car inherits from Vehicle and adds number of doors."""

    def __init__(self, brand, speed, doors):
        super().__init__(brand, speed)  # call the parent's __init__
        self.doors = doors

    def show_info(self):
        super().show_info()
        print(f"Doors: {self.doors}")


class Bike(Vehicle):
    """Bike inherits from Vehicle and adds whether it has gears."""

    def __init__(self, brand, speed, has_gears):
        super().__init__(brand, speed)
        self.has_gears = has_gears

    def show_info(self):
        super().show_info()
        print(f"Has gears: {'Yes' if self.has_gears else 'No'}")


# --- Demo (no input needed) ---
# change this value to try your own input
my_car = Car("Maruti Suzuki", 180, 4)
my_car.show_info()

print()

# change this value to try your own input
my_bike = Bike("Royal Enfield", 140, True)
my_bike.show_info()

# Sample run (python3 02_inheritance.py):
# Brand: Maruti Suzuki, Top speed: 180 km/h
# Doors: 4
#
# Brand: Royal Enfield, Top speed: 140 km/h
# Has gears: Yes
