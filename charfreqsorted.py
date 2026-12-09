def char_frequency_sorted(s):
    freq = {}
    for ch in s:
        freq[ch] = freq.get(ch, 0) + 1
    return sorted(freq.items())