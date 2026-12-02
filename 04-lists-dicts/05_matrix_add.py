# Matrix Addition — Lists
# Adds two matrices of the same size, element by element.

# change these values to try your own input
matrix_a = [[1, 2, 3],
            [4, 5, 6]]
matrix_b = [[7, 8, 9],
            [10, 11, 12]]

rows = len(matrix_a)
cols = len(matrix_a[0])

result = []
for i in range(rows):
    row = []
    for j in range(cols):
        row.append(matrix_a[i][j] + matrix_b[i][j])
    result.append(row)

print("Matrix A:")
for row in matrix_a:
    print(row)
print("Matrix B:")
for row in matrix_b:
    print(row)
print("A + B:")
for row in result:
    print(row)

# Sample run:
# $ python3 05_matrix_add.py
# Matrix A:
# [1, 2, 3]
# [4, 5, 6]
# Matrix B:
# [7, 8, 9]
# [10, 11, 12]
# A + B:
# [8, 10, 12]
# [14, 16, 18]
