def anagram(n1: int, n2: int) -> bool:
    if n1 == n2:
        return True

    freq = [0] * 10

    if n1 == 0:
        freq[0] += 1
    else:
        while n1 > 0:
            freq[n1 % 10] += 1
            n1 //= 10

    if n2 == 0:
        freq[0] -= 1
    else:
        while n2 > 0:
            freq[n2 % 10] -= 1
            n2 //= 10

    return all(count == 0 for count in freq)