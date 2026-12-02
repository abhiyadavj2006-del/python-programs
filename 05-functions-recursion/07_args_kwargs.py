# *args and **kwargs — Functions
# *args collects extra positional arguments into a tuple,
# **kwargs collects extra keyword arguments into a dict.

def add_all(*args):
    """Add any number of numbers together."""
    total = 0
    for num in args:
        total += num
    return total

def introduce(name, *hobbies, **details):
    """Greet someone, list their hobbies and show extra details."""
    print(f"Name: {name}")
    print(f"Hobbies: {hobbies}")
    print(f"Details: {details}")

# change these values to try your own input
print("add_all(1, 2, 3)        =", add_all(1, 2, 3))
print("add_all(10, 20, 30, 40) =", add_all(10, 20, 30, 40))
print("add_all()               =", add_all())

print()
introduce("Abhi", "coding", "reading", age=19, course="BTech CSE")

# Sample run:
# $ python3 07_args_kwargs.py
# add_all(1, 2, 3)        = 6
# add_all(10, 20, 30, 40) = 100
# add_all()               = 0
#
# Name: Abhi
# Hobbies: ('coding', 'reading')
# Details: {'age': 19, 'course': 'BTech CSE'}
