import numpy as np


def max_element_coords(arr):
    data = np.asarray(arr)
    if data.ndim != 2 or data.size == 0:
        return None
    flat_idx = int(np.argmax(data))
    row, col = np.unravel_index(flat_idx, data.shape)
    return int(row), int(col)