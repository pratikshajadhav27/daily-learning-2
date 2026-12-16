import numpy as np


def row_l2_norms(arr):
    data = np.asarray(arr, dtype=float)
    if data.ndim != 2 or data.size == 0:
        return np.array([])
    return np.linalg.norm(data, axis=1)