import numpy as np


def row_adjacent_diffs(arr):
    data = np.asarray(arr)
    if data.ndim != 2 or data.shape[1] < 2:
        return np.array([])
    return np.diff(data, axis=1)