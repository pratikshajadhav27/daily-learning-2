def is_identity_matrix(matrix):
    if not matrix or not matrix[0]:
        return False
    n = len(matrix)
    if any(len(row) != n for row in matrix):
        return False
    for r in range(n):
        for c in range(n):
            expected = 1 if r == c else 0
            if matrix[r][c] != expected:
                return False
    return True