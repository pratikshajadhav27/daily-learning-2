def is_automorphic(n):
    if n < 0:
        return False
    return str(n * n).endswith(str(n))