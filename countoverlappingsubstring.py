def count_overlapping_substring(s, sub):
    if not sub or len(sub) > len(s):
        return 0
    count = 0
    for i in range(len(s) - len(sub) + 1):
        if s[i : i + len(sub)] == sub:
            count += 1
    return count