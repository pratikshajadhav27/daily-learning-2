def snake_traversal(matrix):
    if not matrix or not matrix[0]:
        return []
    result = []
    for r, row in enumerate(matrix):
        if r % 2 == 0:
            result.extend(row)
        else:
            result.extend(row[::-1])
    return result