import numpy as np


def pairwise_euclidean_rows_2d(arr):
    data = np.asarray(arr, dtype=float)
    if data.ndim != 2 or data.size == 0:
        return np.array([])
    diffs = data[:, None, :] - data[None, :, :]
    return np.linalg.norm(diffs, axis=2)