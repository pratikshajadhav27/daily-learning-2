import numpy as np


def column_products_2d(arr):
    data = np.asarray(arr)
    if data.ndim != 2 or data.size == 0:
        return np.array([])
    return np.prod(data, axis=0)