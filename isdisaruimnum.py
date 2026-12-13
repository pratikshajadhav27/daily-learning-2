def is_disarium_number(n):
    if n < 0:
        return False
    total = sum(int(d) ** idx for idx, d in enumerate(str(n), start=1))
    return total == n