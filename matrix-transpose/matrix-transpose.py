import numpy as np

def matrix_transpose(A):
    """
    Return the transpose of matrix A (swap rows and columns).
    """
    A = np.asarray(A)
    r, c = A.shape
    result = np.zeros((c, r))
    for i, row in enumerate(A):
        for j, col in enumerate(row):
            result[j, i] = col

    return result