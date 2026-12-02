# A Simple Decorator — Functions
# A decorator that logs when a function starts and finishes,
# and how long it took.

import time

def log_and_time(func):
    """Decorator: logs the call and prints how long it took."""
    def wrapper(*args, **kwargs):
        print(f"Calling {func.__name__}...")
        start = time.time()
        result = func(*args, **kwargs)
        elapsed = time.time() - start
        print(f"{func.__name__} finished in {elapsed:.6f} seconds")
        return result
    return wrapper

@log_and_time
def greet(name):
    """A simple function to demonstrate the decorator."""
    time.sleep(0.1)  # pretend to do some work
    return f"Hello, {name}!"

# change this value to try your own input
message = greet("Abhi")
print(message)

# Sample run:
# $ python3 06_decorators_intro.py
# Calling greet...
# greet finished in 0.100140 seconds
# Hello, Abhi!
