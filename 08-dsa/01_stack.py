# 01_stack.py
# Topic: DSA - Stack (LIFO: Last In, First Out)
# What it does: A Stack class built on a Python list, with push, pop,
# peek and is_empty, plus a demo that shows the LIFO order.

class Stack:
    """A stack: the last item pushed is the first one popped."""

    def __init__(self):
        self.items = []   # bottom of the stack is items[0]

    def push(self, item):
        """Add an item on top of the stack."""
        self.items.append(item)

    def pop(self):
        """Remove and return the top item (None if empty)."""
        if self.is_empty():
            print("Stack is empty! Nothing to pop.")
            return None
        return self.items.pop()

    def peek(self):
        """Look at the top item without removing it."""
        if self.is_empty():
            return None
        return self.items[-1]

    def is_empty(self):
        return len(self.items) == 0

    def size(self):
        return len(self.items)

    def __str__(self):
        return str(self.items)


# --- Demo (no input needed) ---
# change this value to try your own input
stack = Stack()
print("Is the stack empty?", stack.is_empty())

for value in [10, 20, 30]:
    stack.push(value)
    print(f"Pushed {value}  ->  stack: {stack}")

print(f"Top element (peek): {stack.peek()}")
print(f"Stack size: {stack.size()}")

print("\nPopping all items (LIFO order):")
while not stack.is_empty():
    print(f"Popped {stack.pop()}  ->  stack: {stack}")

print("Is the stack empty now?", stack.is_empty())
stack.pop()   # popping from an empty stack -> warning

# Sample run (python3 01_stack.py):
# Is the stack empty? True
# Pushed 10  ->  stack: [10]
# Pushed 20  ->  stack: [10, 20]
# Pushed 30  ->  stack: [10, 20, 30]
# Top element (peek): 30
# Stack size: 3
#
# Popping all items (LIFO order):
# Popped 30  ->  stack: [10, 20]
# Popped 20  ->  stack: [10]
# Popped 10  ->  stack: []
# Is the stack empty now? True
# Stack is empty! Nothing to pop.
