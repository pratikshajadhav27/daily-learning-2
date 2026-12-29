import numpy as np


def row_cumprod_2d(arr):
    data = np.asarray(arr, dtype=float)
    if data.ndim != 2 or data.size == 0:
        return np.array([])
    return np.cumprod(data, axis=1)