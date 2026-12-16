import numpy as np


def extract_main_diagonal(arr):
    data = np.asarray(arr)
    if data.ndim != 2 or data.size == 0:
        return np.array([])
    return np.diag(data)