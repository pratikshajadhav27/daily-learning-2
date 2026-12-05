def butterfly_pattern(n):
    for i in range(1, n + 1):
        spaces = "  " * (2 * (n - i))
        print("* " * i + spaces + "* " * i)
    for i in range(n - 1, 0, -1):
        spaces = "  " * (2 * (n - i))
        print("* " * i + spaces + "* " * i)