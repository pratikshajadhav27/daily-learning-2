def is_spy_number(n):
    if n < 0:
        return False
    digits = [int(d) for d in str(n)]
    digit_sum = sum(digits)
    digit_prod = 1
    for d in digits:
        digit_prod *= d
    return digit_sum == digit_prod