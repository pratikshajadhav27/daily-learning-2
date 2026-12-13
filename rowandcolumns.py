def row_and_col_sums(matrix):
    if not matrix or not matrix[0]:
        return [], []
    rows = len(matrix)
    cols = len(matrix[0])
    row_sums = [sum(row) for row in matrix]
    col_sums = [sum(matrix[r][c] for r in range(rows)) for c in range(cols)]
    return row_sums, col_sums