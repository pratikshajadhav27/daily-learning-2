def rotate_matrix_90_clockwise(matrix):
    if not matrix or not matrix[0]:
        return []
    flipped = matrix[::-1]
    rows = len(flipped)
    cols = len(flipped[0])
    return [[flipped[r][c] for r in range(rows)] for c in range(cols)]