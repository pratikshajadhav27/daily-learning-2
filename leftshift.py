from typing import List


def leftShift(arr: List[int], K: int) -> List[int]:
    n = len(arr)
    if n == 0 or K <= 0:
        return arr

    if K >= n:
        arr[:] = [0] * n
        return arr

    arr[:] = arr[K:] + [0] * K
    return arr