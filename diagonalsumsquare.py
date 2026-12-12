def diagonal_sum_square(matrix):
    if not matrix or not matrix[0]:
        return 0
    n = len(matrix)
    if any(len(row) != n for row in matrix):
        return 0
    total = 0
    for i in range(n):
        total += matrix[i][i]
        if i != n - 1 - i:
            total += matrix[i][n - 1 - i]
    return total