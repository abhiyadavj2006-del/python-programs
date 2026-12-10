# 12_doubly_linked_list.py
# Topic: DSA - Doubly Linked List
# This program builds a doubly linked list: every node points
# both forwards and backwards, so the list can be walked in
# either direction.

class Node:
    """One node: data, a next link and a previous link."""

    def __init__(self, data):
        self.data = data
        self.next = None
        self.prev = None


class DoublyLinkedList:
    """A doubly linked list with insert-at-end and two-way display."""

    def __init__(self):
        self.head = None
        self.tail = None

    def insert(self, data):
        new_node = Node(data)
        if self.head is None:
            self.head = self.tail = new_node
            return
        new_node.prev = self.tail
        self.tail.next = new_node
        self.tail = new_node

    def display_forward(self):
        values = []
        current = self.head
        while current is not None:
            values.append(str(current.data))
            current = current.next
        print(" <-> ".join(values))

    def display_backward(self):
        values = []
        current = self.tail
        while current is not None:
            values.append(str(current.data))
            current = current.prev
        print(" <-> ".join(values))


dll = DoublyLinkedList()
for value in [10, 20, 30]:  # change these values to try your own input
    dll.insert(value)

print("Forward: ", end="")
dll.display_forward()
print("Backward:", end=" ")
dll.display_backward()

# Sample run:
#   $ python3 12_doubly_linked_list.py
#   Output:
#   Forward: 10 <-> 20 <-> 30
#   Backward: 30 <-> 20 <-> 10
