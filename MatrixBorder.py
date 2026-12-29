import numpy as np


def pad_matrix_border_2d(arr, pad_width=1, constant_value=0):
    data = np.asarray(arr)
    if data.ndim != 2 or data.size == 0 or pad_width < 0:
        return np.array([])
    return np.pad(data, pad_width=pad_width, mode="constant", constant_values=constant_value)