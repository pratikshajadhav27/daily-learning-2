def rotateArray(arr: list[int], r: int) -> list[int]:
    n = len(arr)
    if n == 0:
        return arr

    r %= n
    if r == 0:
        return arr

    arr.reverse()
    arr[:r] = reversed(arr[:r])
    arr[r:] = reversed(arr[r:])
    return arr