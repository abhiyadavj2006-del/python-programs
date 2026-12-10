# 05_exception_handling.py
# Topic: Advanced Functions - try / except / else / finally
# This program shows the full exception-handling pattern: try the
# risky code, catch specific errors, run else when nothing failed,
# and always run finally.

def safe_divide(a, b):
    """Divide a by b, handling a zero divisor gracefully."""
    try:
        result = a / b
    except ZeroDivisionError:
        print(f"  Cannot divide {a} by zero!")
        return None
    else:
        print(f"  {a} / {b} = {result} (no error, so else ran)")
        return result
    finally:
        print("  (finally always runs)")


def to_int(text):
    """Convert text to int, handling bad input."""
    try:
        return int(text)
    except ValueError:
        print(f"  {text!r} is not a number!")
        return None


print("Dividing 10 by 2:")
safe_divide(10, 2)
print("Dividing 10 by 0:")
safe_divide(10, 0)
print("Converting '42':", to_int("42"))
print("Converting 'abc':", to_int("abc"))

# Sample run:
#   $ python3 05_exception_handling.py
#   Output:
#   Dividing 10 by 2:
#     10 / 2 = 5.0 (no error, so else ran)
#     (finally always runs)
#   Dividing 10 by 0:
#     Cannot divide 10 by zero!
#     (finally always runs)
#   Converting '42': 42
#     'abc' is not a number!
#   Converting 'abc': None
