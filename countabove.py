import numpy as np


def count_above_threshold_rows_2d(arr, threshold):
    data = np.asarray(arr, dtype=float)
    if data.ndim != 2 or data.size == 0:
        return np.array([], dtype=int)
    mask = np.greater(data, threshold, where=~np.isnan(data), out=np.zeros(data.shape, dtype=bool))
    return np.sum(mask, axis=1)