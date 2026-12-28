import numpy as np


def strict_upper_triangle_2d(arr):
    data = np.asarray(arr)
    if data.ndim != 2 or data.size == 0 or data.shape[0] != data.shape[1]:
        return np.array([])
    rows, cols = np.triu_indices(data.shape[0], k=1)
    return data[rows, cols]