def count_zeros_sorted_matrix(matrix):
    if not matrix or not matrix[0]:
        return 0
    rows, cols = len(matrix), len(matrix[0])
    r, c = rows - 1, 0
    zeros = 0
    while r >= 0 and c < cols:
        if matrix[r][c] == 0:
            zeros += r + 1
            c += 1
        else:
            r -= 1
    return zeros