import numpy as np


def running_max_rows_2d(arr):
    data = np.asarray(arr)
    if data.ndim != 2 or data.size == 0:
        return np.array([])
    return np.maximum.accumulate(data, axis=1)