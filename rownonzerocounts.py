import numpy as np


def row_nonzero_counts(arr):
    data = np.asarray(arr)
    if data.ndim != 2 or data.size == 0:
        return np.array([], dtype=int)
    return np.count_nonzero(data, axis=1)