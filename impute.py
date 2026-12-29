import numpy as np


def impute_nan_col_median_2d(arr, fallback=0.0):
    data = np.asarray(arr, dtype=float)
    if data.ndim != 2 or data.size == 0:
        return np.array([])
    medians = np.nanmedian(data, axis=0)
    medians = np.where(np.isnan(medians), fallback, medians)
    return np.where(np.isnan(data), medians, data)