def count_substring(text, sub):
    if not text or not sub:
        return 0
    count = 0
    idx = text.find(sub)
    while idx != -1:
        count += 1
        idx = text.find(sub, idx + 1)
    return count