def inverted_pyramid(n):
    for i in range(n, 0, -1):
        spaces = " " * (n - i)
        stars = "* " * i
        print(spaces + stars)