def title_case_clean(sentence):
    words = sentence.split()
    return " ".join(w[0].upper() + w[1:].lower() for w in words if w)