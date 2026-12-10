def is_symmetric_matrix(matrix):
    if not matrix or not matrix[0]:
        return False
    n = len(matrix)
    if any(len(row) != n for row in matrix):
        return False
    for r in range(n):
        for c in range(r + 1, n):
            if matrix[r][c] != matrix[c][r]:
                return False
    return True