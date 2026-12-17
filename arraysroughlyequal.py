import numpy as np


def arrays_roughly_equal(arr1, arr2, atol=1e-6):
    a = np.asarray(arr1, dtype=float)
    b = np.asarray(arr2, dtype=float)
    if a.ndim != 2 or b.ndim != 2 or a.shape != b.shape:
        return False
    return bool(np.allclose(a, b, atol=atol))