# 09_binary_search_tree.py
# Topic: DSA - Binary Search Tree (BST)
# This program builds a BST: smaller values go left, larger
# values go right. In-order traversal then prints them sorted.

class Node:
    """One node of the tree: a value, a left and a right child."""

    def __init__(self, value):
        self.value = value
        self.left = None
        self.right = None


class BST:
    """A binary search tree with insert, search and in-order walk."""

    def __init__(self):
        self.root = None

    def insert(self, value):
        self.root = self._insert(self.root, value)

    def _insert(self, node, value):
        if node is None:
            return Node(value)
        if value < node.value:
            node.left = self._insert(node.left, value)
        elif value > node.value:
            node.right = self._insert(node.right, value)
        return node

    def search(self, value):
        node = self.root
        while node is not None:
            if value == node.value:
                return True
            node = node.left if value < node.value else node.right
        return False

    def inorder(self):
        result = []
        self._inorder(self.root, result)
        return result

    def _inorder(self, node, result):
        if node is not None:
            self._inorder(node.left, result)
            result.append(node.value)
            self._inorder(node.right, result)


tree = BST()
for value in [50, 30, 70, 20, 40, 60, 80]:  # change these values to try your own input
    tree.insert(value)

print("In-order traversal (sorted):", tree.inorder())
print("Search 60:", "Found" if tree.search(60) else "Not found")
print("Search 25:", "Found" if tree.search(25) else "Not found")

# Sample run:
#   $ python3 09_binary_search_tree.py
#   Output:
#   In-order traversal (sorted): [20, 30, 40, 50, 60, 70, 80]
#   Search 60: Found
#   Search 25: Not found
