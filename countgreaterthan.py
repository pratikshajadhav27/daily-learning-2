import numpy as np


def count_greater_than(arr, threshold):
    data = np.asarray(arr)
    if data.ndim != 2 or data.size == 0:
        return 0
    return int(np.sum(data > threshold))