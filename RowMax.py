import numpy as np


def row_max_col_indices(arr):
    data = np.asarray(arr)
    if data.ndim != 2 or data.size == 0:
        return np.array([], dtype=int)
    return np.argmax(data, axis=1)