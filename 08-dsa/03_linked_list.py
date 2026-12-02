# 03_linked_list.py
# Topic: DSA - Singly Linked List
# What it does: A Node class and a LinkedList class with insert at the end,
# display, search and delete, plus a demo of all four operations.

class Node:
    """One element of the linked list: data + link to the next node."""

    def __init__(self, data):
        self.data = data
        self.next = None


class LinkedList:
    """A singly linked list (each node points to the next one)."""

    def __init__(self):
        self.head = None

    def insert(self, data):
        """Add a node with the given data at the END of the list."""
        new_node = Node(data)
        if self.head is None:
            self.head = new_node
            return
        current = self.head
        while current.next is not None:
            current = current.next
        current.next = new_node

    def display(self):
        """Print the list as: 10 -> 20 -> 30 -> None"""
        if self.head is None:
            print("List is empty.")
            return
        current = self.head
        while current is not None:
            print(current.data, end=" -> ")
            current = current.next
        print("None")

    def search(self, value):
        """Return True if value is in the list, else False."""
        current = self.head
        while current is not None:
            if current.data == value:
                return True
            current = current.next
        return False

    def delete(self, value):
        """Delete the FIRST node that holds value. Returns True if deleted."""
        if self.head is None:
            return False
        if self.head.data == value:   # value is in the first node
            self.head = self.head.next
            return True
        current = self.head
        while current.next is not None:
            if current.next.data == value:
                current.next = current.next.next
                return True
            current = current.next
        return False


# --- Demo (no input needed) ---
# change this value to try your own input
ll = LinkedList()
for value in [10, 20, 30, 40]:
    ll.insert(value)

print("Linked list after inserting 10, 20, 30, 40:")
ll.display()

print(f"\nSearch for 30: {'Found' if ll.search(30) else 'Not found'}")
print(f"Search for 99: {'Found' if ll.search(99) else 'Not found'}")

print("\nDeleting 20...")
ll.delete(20)
ll.display()

print("\nDeleting 10 (the head)...")
ll.delete(10)
ll.display()

print("\nTrying to delete 99 (not in the list)...")
print("Deleted!" if ll.delete(99) else "Not found, nothing deleted.")
ll.display()

# Sample run (python3 03_linked_list.py):
# Linked list after inserting 10, 20, 30, 40:
# 10 -> 20 -> 30 -> 40 -> None
#
# Search for 30: Found
# Search for 99: Not found
#
# Deleting 20...
# 10 -> 30 -> 40 -> None
#
# Deleting 10 (the head)...
# 30 -> 40 -> None
#
# Trying to delete 99 (not in the list)...
# Not found, nothing deleted.
# 30 -> 40 -> None
