def mirror_matrix_horizontal(matrix):
    if not matrix or not matrix[0]:
        return []
    return [row[::-1] for row in matrix]