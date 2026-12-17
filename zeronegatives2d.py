import numpy as np


def zero_negatives_2d(arr):
    data = np.asarray(arr)
    if data.ndim != 2 or data.size == 0:
        return np.array([])
    return np.maximum(data, 0)