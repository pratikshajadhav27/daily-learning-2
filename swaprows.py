import numpy as np


def swap_rows(arr, r1, r2):
    data = np.asarray(arr)
    if data.ndim != 2 or data.size == 0:
        return np.array([])
    rows = data.shape[0]
    if not (0 <= r1 < rows and 0 <= r2 < rows):
        return data.copy()
    swapped = data.copy()
    swapped[[r1, r2]] = swapped[[r2, r1]]
    return swapped