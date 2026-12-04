def number_pyramid(n):
    for i in range(1, n + 1):
        spaces = "  " * (n - i)
        inc = [str(x) for x in range(1, i + 1)]
        dec = [str(x) for x in range(i - 1, 0, -1)]
        print(spaces + " ".join(inc + dec))