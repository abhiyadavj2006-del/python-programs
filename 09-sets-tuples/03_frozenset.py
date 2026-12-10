# 03_frozenset.py
# Topic: Sets and Tuples - frozenset (an immutable set)
# This program shows a frozenset: like a set, but it cannot be
# changed after creation, so it can even be a dictionary key.

fs = frozenset([1, 2, 3])  # change these values to try your own input
print("Frozenset:", fs)
print("Union with {4, 5}:", fs | {4, 5})
print("Is 2 in it?", 2 in fs)

try:
    fs.add(4)
except AttributeError as e:
    print("Cannot add to a frozenset:", e)

print("Frozenset as a dict key:", {fs: "numbers 1-3"})

# Sample run:
#   $ python3 03_frozenset.py
#   Output:
#   Frozenset: frozenset({1, 2, 3})
#   Union with {4, 5}: frozenset({1, 2, 3, 4, 5})
#   Is 2 in it? True
#   Cannot add to a frozenset: 'frozenset' object has no attribute 'add'
#   Frozenset as a dict key: {frozenset({1, 2, 3}): 'numbers 1-3'}
