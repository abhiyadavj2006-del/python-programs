# 16_flatten_nested_list.py
# Topic: Lists - recursion on nested lists
# This program flattens a nested list (lists inside lists, at
# any depth) into a single flat list.

def flatten(nested):
    """Return a flat list with every non-list element, in order."""
    flat = []
    for item in nested:
        if isinstance(item, list):
            flat.extend(flatten(item))
        else:
            flat.append(item)
    return flat


nested = [[1, 2], [3, [4, 5]], 6]  # change this value to try your own input

print("Nested list:", nested)
print("Flattened:", flatten(nested))

# Sample run:
#   $ python3 16_flatten_nested_list.py
#   Output:
#   Nested list: [[1, 2], [3, [4, 5]], 6]
#   Flattened: [1, 2, 3, 4, 5, 6]
