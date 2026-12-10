# 07_pythagorean_triples.py
# Topic: Math and Number Theory - Pythagorean triples
# This program finds all triples (a, b, c) with a^2 + b^2 = c^2
# and c up to a given limit.

limit = 20  # change this value to try your own input

triples = []
for a in range(1, limit + 1):
    for b in range(a, limit + 1):
        c_squared = a * a + b * b
        c = int(c_squared ** 0.5)
        if c <= limit and c * c == c_squared:
            triples.append((a, b, c))

print("Pythagorean triples with c <=", limit, ":")
for triple in triples:
    print(" ", triple)

# Sample run:
#   $ python3 07_pythagorean_triples.py
#   Output:
#   Pythagorean triples with c <= 20 :
#     (3, 4, 5)
#     (5, 12, 13)
#     (6, 8, 10)
#     (8, 15, 17)
#     (9, 12, 15)
#     (12, 16, 20)
