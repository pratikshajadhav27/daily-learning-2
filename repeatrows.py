import numpy as np


def repeat_rows_2d(arr, repeats=2):
    data = np.asarray(arr)
    if data.ndim != 2 or data.size == 0 or repeats <= 0:
        return np.array([])
    return np.repeat(data, repeats, axis=0)