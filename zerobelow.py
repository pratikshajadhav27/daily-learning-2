import numpy as np


def zero_below_threshold_2d(arr, threshold=0.0):
    data = np.asarray(arr)
    if data.ndim != 2 or data.size == 0:
        return np.array([])
    zero_val = np.zeros(1, dtype=data.dtype)[0]
    return np.where(data < threshold, zero_val, data)