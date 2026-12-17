import numpy as np


def row_std_devs(arr):
    data = np.asarray(arr, dtype=float)
    if data.ndim != 2 or data.size == 0:
        return np.array([])
    return np.std(data, axis=1)