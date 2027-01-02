import numpy as np


def row_correlation_matrix_2d(arr):
    data = np.asarray(arr, dtype=float)
    if data.ndim != 2 or data.shape[0] < 2 or data.shape[1] < 2:
        return np.array([])
    return np.corrcoef(data)