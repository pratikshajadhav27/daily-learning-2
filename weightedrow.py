import numpy as np


def weighted_row_means_2d(arr, weights):
    data = np.asarray(arr, dtype=float)
    w = np.asarray(weights, dtype=float)
    if data.ndim != 2 or data.size == 0 or w.ndim != 1 or w.shape[0] != data.shape[1]:
        return np.array([])
    w_sum = np.sum(w)
    if np.isclose(w_sum, 0.0):
        return np.array([])
    return np.average(data, axis=1, weights=w)