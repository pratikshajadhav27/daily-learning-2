def capitalize_words(sentence):
    words = sentence.split()
    return " ".join(w[0].upper() + w[1:].lower() for w in words)