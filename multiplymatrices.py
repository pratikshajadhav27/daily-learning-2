def multiply_matrices(a, b):
    if not a or not a[0] or not b or not b[0]:
        return []
    rows_a, cols_a = len(a), len(a[0])
    cols_b = len(b[0])
    if cols_a != len(b):
        return []
    result = [[0] * cols_b for _ in range(rows_a)]
    for i in range(rows_a):
        for k in range(cols_a):
            for j in range(cols_b):
                result[i][j] += a[i][k] * b[k][j]
    return result