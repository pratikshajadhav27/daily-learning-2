def find_saddle_point(matrix):
    if not matrix or not matrix[0]:
        return None
    rows, cols = len(matrix), len(matrix[0])
    for r in range(rows):
        row_min = min(matrix[r])
        for c in range(cols):
            if matrix[r][c] == row_min:
                col_max = max(matrix[i][c] for i in range(rows))
                if matrix[r][c] == col_max:
                    return matrix[r][c]
    return None