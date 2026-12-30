import numpy as np


def l2_normalize_rows_2d(arr, eps=1e-12):
    data = np.asarray(arr, dtype=float)
    if data.ndim != 2 or data.size == 0:
        return np.array([])
    norms = np.linalg.norm(data, axis=1, keepdims=True)
    return np.where(norms <= eps, 0.0, data / np.where(norms <= eps, 1.0, norms))