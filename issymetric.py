import numpy as np


def is_symmetric_2d(arr, rtol=1e-5, atol=1e-8):
    data = np.asarray(arr, dtype=float)
    if data.ndim != 2 or data.size == 0 or data.shape[0] != data.shape[1]:
        return False
    return bool(np.allclose(data, data.T, rtol=rtol, atol=atol))