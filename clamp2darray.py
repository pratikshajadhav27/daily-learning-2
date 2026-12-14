import numpy as np


def clamp_2d_array(arr, low, high):
    data = np.asarray(arr)
    if data.ndim != 2 or data.size == 0:
        return np.array([])
    return np.clip(data, low, high)