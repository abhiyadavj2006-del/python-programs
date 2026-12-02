# 02_queue.py
# Topic: DSA - Queue (FIFO: First In, First Out)
# What it does: A Queue class built on collections.deque, with enqueue,
# dequeue and peek, plus a demo that shows the FIFO order.

from collections import deque


class Queue:
    """A queue: the first item enqueued is the first one dequeued."""

    def __init__(self):
        self.items = deque()

    def enqueue(self, item):
        """Add an item to the back of the queue."""
        self.items.append(item)

    def dequeue(self):
        """Remove and return the front item (None if empty)."""
        if self.is_empty():
            print("Queue is empty! Nothing to dequeue.")
            return None
        return self.items.popleft()

    def peek(self):
        """Look at the front item without removing it."""
        if self.is_empty():
            return None
        return self.items[0]

    def is_empty(self):
        return len(self.items) == 0

    def size(self):
        return len(self.items)

    def __str__(self):
        return str(list(self.items))


# --- Demo (no input needed) ---
# change this value to try your own input
queue = Queue()
print("Is the queue empty?", queue.is_empty())

for name in ["Abhi", "Priya", "Rahul"]:
    queue.enqueue(name)
    print(f"Enqueued {name}  ->  queue: {queue}")

print(f"Front of the queue (peek): {queue.peek()}")
print(f"Queue size: {queue.size()}")

print("\nDequeuing everyone (FIFO order):")
while not queue.is_empty():
    print(f"Dequeued {queue.dequeue()}  ->  queue: {queue}")

print("Is the queue empty now?", queue.is_empty())
queue.dequeue()   # dequeuing from an empty queue -> warning

# Sample run (python3 02_queue.py):
# Is the queue empty? True
# Enqueued Abhi  ->  queue: ['Abhi']
# Enqueued Priya  ->  queue: ['Abhi', 'Priya']
# Enqueued Rahul  ->  queue: ['Abhi', 'Priya', 'Rahul']
# Front of the queue (peek): Abhi
# Queue size: 3
#
# Dequeuing everyone (FIFO order):
# Dequeued Abhi  ->  queue: ['Priya', 'Rahul']
# Dequeued Priya  ->  queue: ['Rahul']
# Dequeued Rahul  ->  queue: []
# Is the queue empty now? True
# Queue is empty! Nothing to dequeue.
