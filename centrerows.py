import numpy as np


def center_rows(arr):
    data = np.asarray(arr, dtype=float)
    if data.ndim != 2 or data.size == 0:
        return np.array([])
    row_means = np.mean(data, axis=1, keepdims=True)
    return data - row_means