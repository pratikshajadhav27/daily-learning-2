import numpy as np


def minmax_scale_columns(arr):
    data = np.asarray(arr, dtype=float)
    if data.ndim != 2 or data.size == 0:
        return np.array([])
    col_min = np.min(data, axis=0, keepdims=True)
    col_max = np.max(data, axis=0, keepdims=True)
    span = col_max - col_min
    return np.where(span == 0, 0.0, (data - col_min) / span)