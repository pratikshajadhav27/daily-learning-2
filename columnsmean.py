import numpy as np


def column_means(arr):
    data = np.asarray(arr, dtype=float)
    if data.ndim != 2 or data.size == 0:
        return np.array([])
    return np.mean(data, axis=0)