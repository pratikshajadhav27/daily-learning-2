def is_string_rotation(s1, s2):
    if len(s1) != len(s2) or not s1:
        return False
    return s2 in (s1 + s1)