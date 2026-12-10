def add_matrices(a, b):
    if not a or not a[0] or len(a) != len(b) or len(a[0]) != len(b[0]):
        return []
    rows, cols = len(a), len(a[0])
    return [[a[r][c] + b[r][c] for c in range(cols)] for r in range(rows)]