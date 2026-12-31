import numpy as np


def anti_diagonal_2d(arr):
    data = np.asarray(arr)
    if data.ndim != 2 or data.size == 0 or data.shape[0] != data.shape[1]:
        return np.array([])
    return np.diag(np.fliplr(data))