import numpy as np


def minmax_scale_rows_2d(arr, eps=1e-12):
    data = np.asarray(arr, dtype=float)
    if data.ndim != 2 or data.size == 0:
        return np.array([])
    row_min = np.min(data, axis=1, keepdims=True)
    row_max = np.max(data, axis=1, keepdims=True)
    span = row_max - row_min
    return np.where(span <= eps, 0.0, (data - row_min) / np.where(span <= eps, 1.0, span))