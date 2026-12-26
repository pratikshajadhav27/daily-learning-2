import numpy as np


def clip_matrix_2d(arr, low, high):
    data = np.asarray(arr)
    if data.ndim != 2 or data.size == 0 or low > high:
        return np.array([])
    return np.clip(data, low, high)