def swap_first_last_chars(sentence):
    words = sentence.split()
    swapped = [w if len(w) <= 1 else w[-1] + w[1:-1] + w[0] for w in words]
    return " ".join(swapped)