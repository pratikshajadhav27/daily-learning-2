import numpy as np


def replace_value_2d(arr, old_val, new_val):
    data = np.asarray(arr)
    if data.ndim != 2 or data.size == 0:
        return np.array([])
    return np.where(data == old_val, new_val, data)