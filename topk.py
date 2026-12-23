import numpy as np


def top_k_col_indices_per_row(arr, k):
    data = np.asarray(arr)
    if data.ndim != 2 or data.size == 0 or k <= 0:
        return np.array([], dtype=int)
    cols = data.shape[1]
    k_eff = min(k, cols)
    idx = np.argpartition(data, -k_eff, axis=1)[:, -k_eff:]
    return idx