import numpy as np


def square_diagonals(arr):
    mat = np.asarray(arr)
    if mat.ndim != 2 or mat.shape[0] != mat.shape[1] or mat.size == 0:
        return None
    main_diag_sum = int(np.trace(mat))
    anti_diag_sum = int(np.trace(np.fliplr(mat)))
    return main_diag_sum, anti_diag_sum