import numpy as np


def column_cumsum(arr):
    data = np.asarray(arr)
    if data.ndim != 2 or data.size == 0:
        return np.array([])
    return np.cumsum(data, axis=0)