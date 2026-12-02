# Matrix Multiplication — Lists
# Multiplies two matrices. The number of columns in A must equal
# the number of rows in B.

# change these values to try your own input
matrix_a = [[1, 2, 3],
            [4, 5, 6]]
matrix_b = [[7, 8],
            [9, 10],
            [11, 12]]

rows_a = len(matrix_a)
cols_a = len(matrix_a[0])
cols_b = len(matrix_b[0])

result = []
for i in range(rows_a):
    row = []
    for j in range(cols_b):
        total = 0
        for k in range(cols_a):
            total += matrix_a[i][k] * matrix_b[k][j]
        row.append(total)
    result.append(row)

print("Matrix A:")
for row in matrix_a:
    print(row)
print("Matrix B:")
for row in matrix_b:
    print(row)
print("A x B:")
for row in result:
    print(row)

# Sample run:
# $ python3 06_matrix_multiply.py
# Matrix A:
# [1, 2, 3]
# [4, 5, 6]
# Matrix B:
# [7, 8]
# [9, 10]
# [11, 12]
# A x B:
# [58, 64]
# [139, 154]
