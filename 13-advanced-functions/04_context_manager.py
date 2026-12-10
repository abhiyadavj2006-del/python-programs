# 04_context_manager.py
# Topic: Advanced Functions - context managers (with statement)
# This program shows two ways to write a context manager: a class
# with __enter__/__exit__, and the @contextmanager decorator.

from contextlib import contextmanager


class Tag:
    """Print <tag> on entry and </tag> on exit."""

    def __init__(self, name):
        self.name = name

    def __enter__(self):
        print(f"<{self.name}>")
        return self

    def __exit__(self, exc_type, exc_value, traceback):
        print(f"</{self.name}>")
        return False


@contextmanager
def heading(text):
    """Print a heading, run the block, then print a closing line."""
    print(f"--- {text} ---")
    yield
    print("--- end ---")


with Tag("greeting"):
    print("Hello from inside the tag!")

with heading("Demo"):
    print("Body of the demo.")

# Sample run:
#   $ python3 04_context_manager.py
#   Output:
#   <greeting>
#   Hello from inside the tag!
#   </greeting>
#   --- Demo ---
#   Body of the demo.
#   --- end ---
