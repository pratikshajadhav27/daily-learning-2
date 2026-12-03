def sum_of_squares(n):
    if n <= 0:
        return 0
    total = 0
    for i in range(1, n + 1):
        total += i * i
    return total