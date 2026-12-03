def number_triangle(n):
    for i in range(1, n + 1):
        row = " ".join(str(num) for num in range(1, i + 1))
        print(row)