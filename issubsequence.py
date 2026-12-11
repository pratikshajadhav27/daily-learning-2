def is_subsequence(sub, main):
    i = 0
    for ch in main:
        if i < len(sub) and ch == sub[i]:
            i += 1
    return i == len(sub)