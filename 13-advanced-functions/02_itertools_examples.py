# 02_itertools_examples.py
# Topic: Advanced Functions - the itertools module
# This program shows itertools: count() and cycle() (infinite,
# cut short with islice), combinations() and permutations().

import itertools

print("count(10), first 5:", list(itertools.islice(itertools.count(10), 5)))
print("cycle(['R','G','B']), first 5:", list(itertools.islice(itertools.cycle(["R", "G", "B"]), 5)))
print("combinations('ABC', 2):", list(itertools.combinations("ABC", 2)))
print("permutations('AB', 2):", list(itertools.permutations("AB", 2)))
print("product([1, 2], ['a', 'b']):", list(itertools.product([1, 2], ["a", "b"])))

# Sample run:
#   $ python3 02_itertools_examples.py
#   Output:
#   count(10), first 5: [10, 11, 12, 13, 14]
#   cycle(['R','G','B']), first 5: ['R', 'G', 'B', 'R', 'G']
#   combinations('ABC', 2): [('A', 'B'), ('A', 'C'), ('B', 'C')]
#   permutations('AB', 2): [('A', 'B'), ('B', 'A')]
#   product([1, 2], ['a', 'b']): [(1, 'a'), (1, 'b'), (2, 'a'), (2, 'b')]
