# 13_dict_sort_by_value.py
# Topic: Dictionaries - sorted() with a key function
# This program sorts a dictionary by its values (not its keys).

marks = {"a": 3, "b": 1, "c": 2}  # change these values to try your own input

ascending = dict(sorted(marks.items(), key=lambda item: item[1]))
descending = dict(sorted(marks.items(), key=lambda item: item[1], reverse=True))

print("Original dict:", marks)
print("Sorted by value (ascending):", ascending)
print("Sorted by value (descending):", descending)

# Sample run:
#   $ python3 13_dict_sort_by_value.py
#   Output:
#   Original dict: {'a': 3, 'b': 1, 'c': 2}
#   Sorted by value (ascending): {'b': 1, 'c': 2, 'a': 3}
#   Sorted by value (descending): {'a': 3, 'c': 2, 'b': 1}
