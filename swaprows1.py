import numpy as np


def swap_rows_2d(arr, row_a, row_b):
    data = np.asarray(arr)
    if data.ndim != 2 or data.size == 0:
        return np.array([])
    n_rows = data.shape[0]
    if not (-n_rows <= row_a < n_rows and -n_rows <= row_b < n_rows):
        return np.array([])
    result = data.copy()
    result[[row_a, row_b]] = result[[row_b, row_a]]
    return result