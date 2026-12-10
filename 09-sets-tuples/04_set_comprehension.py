# 04_set_comprehension.py
# Topic: Sets and Tuples - set comprehensions
# This program builds sets with comprehensions: the set version
# of a list comprehension, with duplicates removed automatically.

squares_of_evens = {x * x for x in range(10) if x % 2 == 0}
print("Squares of even numbers 0-9:", squares_of_evens)

words = ["apple", "banana", "apple", "cherry", "banana"]
unique_lengths = {len(w) for w in words}
print("Unique word lengths in", words, ":", unique_lengths)

vowels_in = {ch for ch in "hello world" if ch in "aeiou"}
print("Vowels in 'hello world':", vowels_in)

# Sample run:
#   $ python3 04_set_comprehension.py
#   Output:
#   Squares of even numbers 0-9: {0, 64, 4, 36, 16}
#   Unique word lengths in ['apple', 'banana', 'apple', 'cherry', 'banana'] : {5, 6}
#   Vowels in 'hello world': {'e', 'o'}
