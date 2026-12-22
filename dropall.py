import numpy as np


def drop_all_zero_rows(arr, tol=0.0):
    data = np.asarray(arr)
    if data.ndim != 2 or data.size == 0:
        return np.array([])
    keep_mask = np.any(np.abs(data) > tol, axis=1)
    return data[keep_mask]