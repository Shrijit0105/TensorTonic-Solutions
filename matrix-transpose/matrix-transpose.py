
import numpy as np

def matrix_transpose(A):
    A = np.asarray(A)

    rows, cols = A.shape

    result = [[0] * rows for _ in range(cols)]

    for i in range(rows):
        for j in range(cols):
            result[j][i] = A[i][j]

    return np.array(result)


m = [[1, 2], [3, 4], [5, 6]]

transposed = matrix_transpose(m)

print(transposed)
print(type(transposed))
